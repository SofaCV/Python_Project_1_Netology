import pandas as pd
from tqdm import tqdm
from pathlib import Path
from config import (
    FILTER,
    FILTER_CRIT,
    SUM_CRIT,
    AVG_CRIT,
    COUNT_CRIT,
    PATH_REPORT,
    CSV_FILE_REPORT,
    COUNT_COL
)
import logging

logger = logging.getLogger(__name__)


class OrderAnalyzer:
    def __init__(self, path):
        self.path = Path(path)
        self.processed_files = 0
        self.failed_files = 0

    def read_file(self):
        """Собирает все CSV-файлы из указанной папки рекурсивно."""
        if not self.path.exists():
            logger.error(f"Папка {self.path} не найдена")
            return []
        try:
            return list(self.path.rglob("*.csv"))
        except Exception as e:
            logger.error(f"Возникла ошибка при чтении {self.path}: {e}")
            return []

    def check_col(self, file, name):
        if COUNT_COL != len(file.columns):
            logger.error(
                f"В файле {name} неправильное количество столбцов: {len(file.columns)} вместо {COUNT_COL}"
            )
            self.failed_files += 1
            return True
        return False

    def filter_delivered(self, file_list):
        """Фильтрация данных по статусу."""
        filt_data = []
        if not file_list:
            logger.error("Список файлов пуст.")
            return pd.DataFrame()
        for f in file_list:
            try:
                p = pd.read_csv(f)
                if self.check_col(p, f.name):
                    continue
                p = p[p[FILTER_CRIT] == FILTER]
                if not p.empty:
                    p["file_name"] = f.name
                    filt_data.append(p)
            except Exception as e:
                logger.error(f"Возникла ошибка при чтении файла {f.name}: {e}")
                self.failed_files += 1
        if not filt_data:
            return pd.DataFrame()
        return pd.concat(filt_data, ignore_index=True)
    
    def calculate_metrics(self, df):
        """Расчёт метрик по отфильтрованному DataFrame."""
        result = {}
        try:
            result = {
                "file_name": df["file_name"].iloc[0],
                "revenue": df[SUM_CRIT].sum(),
                "avg_check": df[AVG_CRIT].mean(),
                "count": df[COUNT_CRIT].count(),
            }
            self.processed_files += 1
        except Exception as e:
            result = None
            self.failed_files += 1
            logger.error(
                f"При расчете метрик в файле {df['file_name'].iloc[0]} возникла ошибка: {e}"
            )

        return result

    def writing_in_file(self, data):
        if not data:
            logger.error("Нет данных для записи в файл")
            return
        try:
            PATH_REPORT.mkdir(parents=True, exist_ok=True)
            pd.DataFrame(data).to_csv(PATH_REPORT / CSV_FILE_REPORT, index=False)
        except Exception as e:
            logger.error(
                f"Возникла ошибка записи данных в файл {CSV_FILE_REPORT}: {e}"
            )

    def file_processing(self):
        logger.info(f"Начинаем обработку папки: {self.path}")
        result = []
        file_list = self.read_file()
        df = self.filter_delivered(file_list)
        if df.empty:
            logger.error("Нет данных после фильтрации.")
            return

        for file_name, group in tqdm(df.groupby("file_name"), desc="Обработка: "):
            tqdm.write(f"Читаю: {file_name}")
            metric = self.calculate_metrics(group)
            if metric is not None:
                result.append(metric)
   
        logger.info(f"Успешно обработано файлов: {self.processed_files}")
        logger.info(f"Файлов с ошибками: {self.failed_files}")
        self.writing_in_file(result)
