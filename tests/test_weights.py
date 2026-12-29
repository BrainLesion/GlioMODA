from unittest.mock import patch

import pytest
from auxiliary.zenodo import ZenodoException

from gliomoda.constants import WEIGHTS_FOLDER, ZENODO_RECORD_ID
from gliomoda.weights import check_weights_path


@patch("gliomoda.weights.fetch_record")
def test_check_weights_path(mock_fetch_record):
    expected = WEIGHTS_FOLDER / "weights_v1.0.0"
    mock_fetch_record.return_value = expected

    assert check_weights_path() == expected

    mock_fetch_record.assert_called_once()
    args, kwargs = mock_fetch_record.call_args
    assert args == (ZENODO_RECORD_ID, WEIGHTS_FOLDER)
    # Existing installations store their weights in weights_v<version> folders
    assert kwargs["folder_prefix"] == "weights"


@patch("gliomoda.weights.fetch_record", side_effect=ZenodoException("unreachable"))
def test_check_weights_path_unavailable(mock_fetch_record):
    with pytest.raises(ZenodoException, match="unreachable"):
        check_weights_path()
