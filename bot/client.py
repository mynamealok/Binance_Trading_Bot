import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from .logging_config import get_logger

logger = get_logger(__name__)


class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded"
        })

    def _generate_signature(self, query_string):
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def post(self, endpoint, params):
        # Timestamp is mandatory for Binance APIs
        params['timestamp'] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)

        # Add signature to final payload
        payload = f"{query_string}&signature={signature}"
        url = f"{self.BASE_URL}{endpoint}"

        logger.info(f"API Request: POST {url} | Params: {params}")

        try:
            response = self.session.post(url, data=payload)
            response.raise_for_status()
            data = response.json()
            logger.info(f"API Response: {data}")
            return data
        except requests.exceptions.RequestException as e:
            logger.error(f"Network/API Error: {e}")
            if e.response is not None:
                logger.error(f"API Error Content: {e.response.text}")
                raise Exception(f"Binance API Error: {e.response.json().get('msg', 'Unknown Error')}")
            raise Exception("Failed to connect to Binance API")