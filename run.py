from src.analyzer import OrderAnalyzer
from config import CSV_FILE_PATH
from src.logger_config import setup_logger


def main():
    setup_logger()

    reader = OrderAnalyzer(CSV_FILE_PATH)
    reader.file_processing()


if __name__ == "__main__":
    main()
