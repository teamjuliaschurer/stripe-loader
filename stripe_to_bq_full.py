import os, sys
from google.cloud import bigquery

def main():
    print("[SMOKE] Running as:", os.environ.get("USER"))
    print("[SMOKE] Project:", os.environ.get("GCP_PROJECT_ID"))
    print("[SMOKE] BQ Location:", os.environ.get("BQ_LOCATION"))
    
    try:
        bigquery.Client()
        print("[SMOKE] BigQuery Client OK")
    except Exception as e:
        print("[ERROR] BigQuery Client failed:", e)

    stripe_key = os.environ.get("STRIPE_API_KEY")
    print("[SMOKE] Stripe key present:", bool(stripe_key))

    print("[SMOKE] Finished smoke test.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
