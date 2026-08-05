from app.domain import models


def test_finance_models_are_registered_in_metadata():
    tables = {table.name for table in models.Base.metadata.sorted_tables}

    expected_tables = {
        'users',
        'categories',
        'cards',
        'people',
        'purchases',
        'installments',
        'investments',
        'assets',
        'dividends',
        'goals',
        'revenues',
        'expenses',
        'notifications',
        'transactions',
    }

    assert expected_tables.issubset(tables)


def test_user_model_has_unique_email_constraint():
    user_table = models.Base.metadata.tables['users']

    assert user_table.columns['email'].unique is True
    assert 'email' in user_table.columns
