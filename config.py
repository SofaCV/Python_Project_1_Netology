# файл конфигураций
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE_PATH = BASE_DIR / "data"
PATH_REPORT = BASE_DIR / "reports"
CSV_FILE_REPORT = "summary_report.csv"
PATH_LOGS = BASE_DIR / "logs"
FILE_LOGS = "errors.log"
# Для функции фильтрации
FILTER = "Delivered"
FILTER_CRIT = "status"

# критерий для функции суммы
SUM_CRIT = "total_amount"

# критерий для расчета среднего
AVG_CRIT = "total_amount"

# критерий для подсчета количества
COUNT_CRIT = "order_id"

# список столбцов для проверки 
CHECK_COL = ["", "", "", "",]
