import urllib.request as request
from pathlib import Path
import shutil
import kagglehub
from src.house_price_prediction import logger
import os
from src.house_price_prediction.config.configuration import DataingestionConfig
class Dataingestion:
    def __init__(self,config:DataingestionConfig):
        self.config=config
    def download_file(self):
        if not os.path.exists(self.config.local_data_file):
            dataset_path=kagglehub.dataset_download(self.config.source_url)
            logger.info(f'downloaded:{dataset_path}')
            shutil.copytree(dataset_path,self.config.local_data_file, dirs_exist_ok=True)
            logger.info('file copied to:{self.config.local_data_file}')

        else:
            logger.info('file already exits')

