import pytest

from conftest import load_script

np = pytest.importorskip("numpy")
pytest.importorskip("requests")

linear_regression = load_script("linear_regression.py")


@pytest.fixture
def dataset():
    data_x = np.array([[1.0, 1.0], [1.0, 2.0], [1.0, 3.0]])
    data_y = np.array([[2.0], [4.0], [6.0]])
    return data_x, data_y


def test_sum_of_square_error_is_zero_for_a_perfect_fit(dataset):
    data_x, data_y = dataset
    theta = np.array([[0.0, 2.0]])

    assert linear_regression.sum_of_square_error(data_x, data_y, 3, theta) == 0


def test_sum_of_square_error_matches_the_manual_computation(dataset):
    data_x, data_y = dataset
    theta = np.zeros((1, 2))

    error = linear_regression.sum_of_square_error(data_x, data_y, 3, theta)

    assert error == pytest.approx((2**2 + 4**2 + 6**2) / (2 * 3))


def test_run_steep_gradient_descent_moves_theta_towards_the_solution(dataset):
    data_x, data_y = dataset
    theta = np.zeros((1, 2))

    updated = linear_regression.run_steep_gradient_descent(data_x, data_y, 3, 0.01, theta)

    assert updated.shape == theta.shape
    assert (updated > 0).all()
    assert linear_regression.sum_of_square_error(
        data_x, data_y, 3, updated
    ) < linear_regression.sum_of_square_error(data_x, data_y, 3, theta)


def test_run_steep_gradient_descent_is_a_no_op_at_the_optimum(dataset):
    data_x, data_y = dataset
    theta = np.array([[0.0, 2.0]])

    updated = linear_regression.run_steep_gradient_descent(data_x, data_y, 3, 0.01, theta)

    assert updated == pytest.approx(theta)


def test_repeated_gradient_descent_steps_converge(dataset):
    data_x, data_y = dataset
    theta = np.zeros((1, 2))

    for _ in range(2000):
        theta = linear_regression.run_steep_gradient_descent(data_x, data_y, 3, 0.05, theta)

    assert linear_regression.sum_of_square_error(data_x, data_y, 3, theta) < 0.01


def test_collect_dataset_parses_the_downloaded_csv(monkeypatch):
    class FakeResponse:
        text = "ADR,Rating\n78.9,1.1\n56.1,0.9\n"

    monkeypatch.setattr(linear_regression.requests, "get", lambda *_, **__: FakeResponse())

    dataset = linear_regression.collect_dataset()

    assert dataset.tolist() == [["78.9", "1.1"], ["56.1", "0.9"]]
