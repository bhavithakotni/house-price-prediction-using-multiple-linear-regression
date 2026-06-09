from src.house_price_prediction.config.configuration import ConfigurationManager
from src.house_price_prediction.components.data_transformation import Datatransormation
from src.house_price_prediction import logger

stage_name=" datatransformation"

class DatatransformationPipeline:
    def __init__(self):
        pass
    def main(self):    
        config=ConfigurationManager()
        data_transformation= config.get_datatransformation()
        data_transformation= Datatransormation(config=data_transformation)
        data_transformation.EDA()
if __name__ == "__main__":
    try:
        logger.info(f">>>>>>stage{stage_name}started<<<<<<")
        obj = DatatransformationPipeline()
        obj.main()
        logger.info(f">>>>>>stage{stage_name} completed<<<<<<\n\nx===============x")
    except Exception as e:
        logger.exception(e)
        raise e


    