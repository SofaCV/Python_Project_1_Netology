# файл конфигураций
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE_PATH = BASE_DIR / "data"
CSV_FILE_REPORT = BASE_DIR / "reports" / "summary_report.csv"
FILE_REPORT = BASE_DIR / "logs" / "errors.log"

# Для функции фильтрации
FILTER = "Delivered"
FILTER_CRIT = "status"

# критерий для функции суммы
SUM_CRIT = "total_amount"

# критерий для расчета среднего
AVG_CRIT = "total_amount"

# критерий для подсчета количества
COUNT_CRIT = "order_id"
