from fetcher import fetch_rates
from processor import extract_rates
from reporter import save_reports
from logger import log

def main():
    log("Starting daily data pipeline")

    data = fetch_rates()
    rates = extract_rates(data)

    save_reports(rates)

    log("Pipeline finished successfully")

if __name__ == "__main__":
    main()
