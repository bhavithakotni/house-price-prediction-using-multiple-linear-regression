from src.house_price_prediction.config.configuration import ConfigurationManager
from src.house_price_prediction.components.training import Training
from src.house_price_prediction import logger

stage_name=" model training"
class TrainingPipeline:
    def __init__(self):
        pass
    def main(self):
        config=ConfigurationManager()
        training_model=config.get_training()
        training_model= Training(config=training_model)
        training_model.model_training()
        
if __name__ == "__main__":
    try:
        logger.info(f">>>>>>stage{stage_name}started<<<<<<")
        obj = TrainingPipeline()
        obj.main()
        logger.info(f">>>>>>stage{stage_name} completed<<<<<<\n\nx===============x")
    except Exception as e:
        logger.exception(e)
        raise e

