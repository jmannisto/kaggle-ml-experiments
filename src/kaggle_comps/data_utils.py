import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

def convert_to_bool_with_map(df, column_name, true_str, false_str):
    """
    Convert categorical column to boolean using pandas .map() method.
    
    Parameters:
    -----------
    df : pd.DataFrame
        The DataFrame containing the column
    column_name : str
        Name of the column to convert
    true_str : str
        The string value that represents True
    false_str : str
        The string value that represents False
    Returns:
    --------
    pd.DataFrame
        DataFrame with converted column
    """
    mapping = {true_str: True, false_str: False}
    df[column_name] = df[column_name].map(mapping)
    return df

def get_db_connection_string(db_name='heart_disease'):
    """Get PostgreSQL connection string

    Args:
        db_name (str, optional): _description_. Defaults to 'heart_disease'.

    Returns:
        _type_: _description_
    """
    user = os.getenv('POSTGRES_USER', 'airflow')
    password = os.getenv('POSTGRES_PASSWORD', 'airflow')
    host = os.getenv('POSTGRES_HOST', 'postgres')
    port = os.getenv('POSTGRES_PORT', '5432')
    
    return f'postgresql://{user}:{password}@{host}:{port}/{db_name}'


def get_engine(db_name='heart_disease'):
    """Create SQLAlchemy engine

    Args:
        db_name (str, optional): _description_. Defaults to 'heart_disease'.

    Returns:
        _type_: _description_
    """
    return create_engine(get_db_connection_string(db_name))


def execute_query(query, db_name='heart_disease'):
    """Execute a SQL query and return results as DataFrame

    Args:
        query (_type_): _description_
        db_name (str, optional): _description_. Defaults to 'heart_disease'.

    Returns:
        _type_: _description_
    """
    engine = get_engine(db_name)
    return pd.read_sql(query, engine)


def insert_dataframe(df, table_name, schema='raw_data', db_name='heart_disease', if_exists='append'):
    """Insert DataFrame into PostgreSQL table

    Args:
        df (_type_): _description_
        table_name (_type_): _description_
        schema (str, optional): _description_. Defaults to 'raw_data'.
        db_name (str, optional): _description_. Defaults to 'heart_disease'.
        if_exists (str, optional): _description_. Defaults to 'append'.
    """
    engine = get_engine(db_name)
    df.to_sql(
        table_name,
        engine,
        schema=schema,
        if_exists=if_exists,
        index=False
    )
    print(f"Inserted {len(df)} rows into {schema}.{table_name}")