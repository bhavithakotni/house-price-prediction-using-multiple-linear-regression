from src.house_price_prediction import logger
from src.house_price_prediction.pipeline.stage1 import DataingestionPipeline
from src.house_price_prediction.pipeline.stage2 import DatatransformationPipeline
from src.house_price_prediction.pipeline.stage3 import TrainingPipeline

stage_name= "dataingestion "

try:
    logger.info(f">>>>>>stage{stage_name}started<<<<<<")
    obj = DataingestionPipeline()
    obj.main()
    logger.info(f">>>>>>stage{stage_name} completed<<<")
except Exception as e:
    logger.exception(e)
    raise e
stage_name= 'datatransformation'
try:
    logger.info(f">>>>>>stage{stage_name}started<<<<<<")
    obj = DatatransformationPipeline()
    obj.main()
    logger.info(f">>>>>>stage{stage_name} completed<<<<<<\n\nx===============x")
except Exception as e:
    logger.exception(e)
    raise e
stage_name= 'model_training'
try:
    logger.info(f">>>>>>stage{stage_name}started<<<<<<")
    obj = TrainingPipeline()
    obj.main()
    logger.info(f">>>>>>stage{stage_name} completed<<<<<<\n\nx===============x")
except Exception as e:
    logger.exception(e)
    raise e