import configparser
import os

config = configparser.RawConfigParser()
current_dir = os.path.dirname(os.path.abspath(__file__))
config_path = os.path.join(current_dir, "..", "configurations", "config.ini")
config.read(config_path)

class ReadConfig:
    @staticmethod
    def getApplicationURL():
        url = config.get("CommonInfo", 'baseURL')
        print(url)
        return url