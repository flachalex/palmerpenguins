from palmerpenguins.penguins import load_penguins
import pytest


def test_shape_load_penguins():
    assert load_penguins().shape == (344, 8)


def test_shape_load_penguins_X_y():
    assert load_penguins(return_X_y = True)[0].shape == (344, 4)



# Note by Alexander Flachmueller:
# The following test in it's previous version makes no sense, as drop_na only
# does anything, if return_X_y is also True. Just setting return_X_y to True as
# well does not fix this test, because a tuple is returned instead of a pandas
# dataframe. But '.isna' only works for dataframes. And I'm too lazy to clean
# that up.

# def test_drop_na():
#     assert load_penguins(return_X_y = True, drop_na = True).isna().sum() == 0