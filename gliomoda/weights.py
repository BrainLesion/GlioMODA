from pathlib import Path

from auxiliary.zenodo import fetch_record

from gliomoda.constants import WEIGHTS_FOLDER, ZENODO_RECORD_ID


def check_weights_path() -> Path:
    """Check if latest weights are present and download them otherwise.

    Raises:
        auxiliary.zenodo.ZenodoException: If there are no local weights and they
            cannot be downloaded.

    Returns:
        Path: Path to the weights folder.
    """
    return fetch_record(
        ZENODO_RECORD_ID,
        WEIGHTS_FOLDER,
        # keeps using the weights_v<version> folders of earlier gliomoda versions
        folder_prefix="weights",
        label="GlioMODA weights",
    )
