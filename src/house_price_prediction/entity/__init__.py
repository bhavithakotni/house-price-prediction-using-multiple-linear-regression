from dataclasses import dataclass
from pathlib import Path
@dataclass(frozen=True)
class DataingestionConfig:
    root_dir: Path
    source_url: str
    local_data_file: Path
    unzip_dir: Path
@dataclass(frozen=True)
class DatatransformationConfig:
    root_dir: Path
    model_dir: Path
    local_data_file: Path

@dataclass(frozen=True)
class TrainingConfig:
    root_dir: Path
    model_dir: Path