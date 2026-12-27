TRAIN_END = "2017-09"
TEST_END = "2018-07"


def split_by_date(df):
    """Separa desarrollo y prueba según la columna `periodo`."""
    train = df[df["periodo"] <= TRAIN_END]
    test = df[(df["periodo"] > TRAIN_END) & (df["periodo"] <= TEST_END)]
    return train, test
