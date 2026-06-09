from src.house_price_prediction.utilis.common import read_yaml,create_directions
from src.house_price_prediction.constant import *
from src.house_price_prediction.entity import DataingestionConfig
from src.house_price_prediction.entity import DatatransformationConfig
from src.house_price_prediction.entity import TrainingConfig
class ConfigurationManager:
    def __init__(self,config_filepath=config_file_path,params_filepath=params_file_path):
        self.config=read_yaml(config_filepath)
        self.params=read_yaml(params_filepath)
        create_directions([self.config.artifacts_root])
    def get_dataingestion_config(self)->DataingestionConfig:
        config=self.config.data_ingestion
        create_directions([config.root_dir])
        dataingestion_config=DataingestionConfig(root_dir=config.root_dir,local_data_file=config.local_data_file,
                                                 source_url=config.source_url,
                                                 unzip_dir=config.unzip_dir)
        return dataingestion_config
    def get_datatransformation(self)->DatatransformationConfig:
        config=self.config.data_transformation
        create_directions([config.root_dir])
        datatransformation_config=DatatransformationConfig(root_dir=config.root_dir,model_dir=config.model_dir,local_data_file=config.local_data_file)
        return datatransformation_config
    def get_training(self)->TrainingConfig:
        config=self.config.training
        create_directions([config.root_dir])
        training_config=TrainingConfig(root_dir=config.root_dir,model_dir=config.model_dir)
        return training_config