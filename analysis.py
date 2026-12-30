"""analysis.py - Analyzing the journal entries using pandas and SQL
(Duck DB)"""

import pandas as pd
import duckdb
from storage import load_entries

DATA_FILE = "data/sample_entries.jsonl"
LOCAL_TIMEZONE = "America/New_York"


def journal_to_df(path: str = DATA_FILE) -> pd.DataFrame:
    """Load the journal into a flat DataFrame with one row per check-in"""
    return entries_to_df(load_entries(path))


def entries_to_df(entries: list) -> pd.DataFrame:
    """Turn a list of entries into a DataFrame with one row per check-in"""

    # Convert the list of dictionaries to a pandas data frame
    df = pd.json_normalize(entries)

    # Rename each of the columns in the dataframe
    df = df.rename(columns={
        "medication.medication_name": "medication",
        "emotion.pleasantness_level": "pleasantness",
        "emotion.energy_level": "energy",
        "emotion.quadrant": "quadrant",
        "emotion.chosen_feeling": "feeling"})

    # Fill columns with no medication with "No medication" instead of NA
    df["medication"] = df["medication"].fillna("No medication")

    # Normalize every timestamp to UTC, then convert to local time so
    # a 9 PM check-in is grouped into the right day and month
    df["logged_at"] = (pd.to_datetime(df["logged_at"], utc=True,
                                      format="ISO8601")
                       .dt.tz_convert(LOCAL_TIMEZONE))
    return df


def mood_by_medication(df: pd.DataFrame) -> pd.DataFrame:
    """Returns a data frame that groups each mood by medication with the rows
    being number of check-ins, average pleasantness and average energy

    Args:
        df (pd.DataFrame): A dataframe containing the entire journal entry

    Returns:
        pd.DataFrame: A grouped dataframe where each column is a medication
        including none and with rows being check-ins, average pleasantness,
        and average energy.
    """

    new_df = (df.groupby("medication")
              .agg(check_ins=("pleasantness", "size"),
                   avg_pleasantness=("pleasantness", "mean"),
                   avg_energy=("energy", "mean"))
              .round(2)
              .sort_values("avg_pleasantness", ascending=False))

    return new_df


def sql_mood_by_medication(path: str = DATA_FILE) -> pd.DataFrame:
    """Returns a data frame that groups each mood by medication.

    Args:
        path (str): The path to a file holding the journal entries. Defaults
        to DATA_FILE.

    Returns:
        pd.DataFrame: A grouped dataframe where each column is a medication
        including none and with rows being check-ins, average pleasantness,
        and average energy.
    """

    query = f"""
        SELECT coalesce(medication.medication_name, 'No medication')
        as medication, count(*) as check_ins,
        ROUND(AVG(emotion.pleasantness_level),2) as
        avg_pleasantness, ROUND(AVG(emotion.energy_level),2) as avg_energy
        FROM read_json_auto('{path}')
        GROUP BY medication.medication_name
        ORDER BY avg_pleasantness desc

    """

    # Return the dataframe
    return duckdb.sql(query).df()


def last_days(df: pd.DataFrame, days_since: int) -> pd.DataFrame:
    """A function that only returns a select number of journal entries x days
    from today

    Args:
        df (pd.DataFrame): a journal entry
        days (int): the number of days from the current day

    Returns:
        pd.DataFrame: a pandas dataframe containing all the journal entries
        for a set number of days until today
    """
    newest_date = df["logged_at"].max()
    cutoff_date = newest_date - pd.Timedelta(days=days_since)

    new_df = df[(df["logged_at"] <= newest_date) &
                (df["logged_at"] > cutoff_date)]

    return new_df


def rank_by(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """A function that will return a data frame which ranks the specific word/
    feeling across the journal

    Args:
        df (pd.DataFrame): a dataframe containing journal entries
        column (str): The column you want to rank "feeling" or quadrant"

    Returns:
        pd.DataFrame: a dataframe sorted by rankinging feelings
    """

    new_df = (df.groupby(by=column)
              .size().reset_index(name="count")
              .sort_values("count", ascending=False).reset_index(drop=True)
              )
    return new_df


def rank_by_medication(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Rank how often each feeling or quadrant appears per medication

    Args:
        df (pd.DataFrame): a dataframe containing journal entries
        column (str): a column "feeling" or "quadrant"

    Returns:
        pd.DataFrame: A dataframe containing medications, a column and the
        count associated with it
    """

    new_df = (df[["medication", column]]  # select
              .groupby(["medication", column])
              .size().reset_index(name="count")
              .sort_values(["medication", "count"], ascending=[True, False])
              .reset_index(drop=True)
              )

    return new_df


def sql_rank_by_medication(column: str, df: pd.DataFrame) -> pd.DataFrame:
    """Rank how often each feeling or quadrant appears per medication, in SQL

    Args:
        column (str): a column, "feeling" or "quadrant"
        df (pd.DataFrame): a dataframe containing journal entries

    Returns:
        pd.DataFrame: A dataframe containing medications, a column and the
                count associated with it
    """

    # chosen_column = ""

    # if column == "feeling":
    #     chosen_column = "emotion.chosen_feeling"
    # elif column == "emotion":
    #     chosen_column = "emotion.chosen_emotion"

    query = f"""
        SELECT medication, {column}, count({column}) as count
        FROM df
        GROUP BY medication, {column}
        ORDER BY medication ASC, count DESC

    """

    # Return the dataframe
    return duckdb.sql(query).df()


def mood_by_medication_month(df: pd.DataFrame) -> pd.DataFrame:
    """Create a dataframe grouping the check-ins by medication and by month.

    Args:
        df (pd.DataFrame): A data frame containing journal entries

    Returns:
        pd.DataFrame: A dataframe containing five columns, medication, month,
        number of check-ins, average pleasantness level, and average energy
        level
    """

    new_df = (df[["medication", "pleasantness", "energy"]]
              .assign(month=df["logged_at"].dt.strftime("%Y-%m"))
              .groupby(["medication", "month"])
              .agg(check_ins=("pleasantness", "size"),
                   avg_pleasantness=("pleasantness", "mean"),
                   avg_energy=("energy", "mean"))
              .round(2)
              .reset_index()
              .sort_values(["month", "medication"], ascending=[True, True])
              .reset_index(drop=True)
              )

    return new_df


def mood_by_month(df: pd.DataFrame) -> pd.DataFrame:
    """Return number of check-ins, average pleasantness level, and average
    energy level by month

    Args:
        df (pd.DataFrame): A data frame containing journal entries

    Returns:
        pd.DataFrame: check-ins grouped by month showing the average
        pleasantness and energy levels
    """

    new_df = (df[["pleasantness", "energy"]]
              .assign(month=df["logged_at"].dt.strftime("%Y-%m"))
              .groupby("month")
              .agg(check_ins=("energy", "size"),
                   avg_pleasantness=("pleasantness", "mean"),
                   avg_energy=("energy", "mean"))
              .round(2)
              .reset_index()
              )

    return new_df


if __name__ == "__main__":
    journal = journal_to_df()
    print(mood_by_month(journal))
