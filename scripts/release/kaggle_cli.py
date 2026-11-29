# Run the kaggle CLI against www.kaggle.com/api; the proxy injects the real bearer token for that host.
# Token introspection would send the placeholder in the request body, so it is skipped (username is known).
import sys, kagglesdk.kaggle_env as e
e._env_to_endpoint[e.KaggleEnv.PROD] = "https://www.kaggle.com/api"
from kaggle.api.kaggle_api_extended import KaggleApi
KaggleApi._introspect_token = lambda self, tok: "sandeshparjanya"
from kaggle.cli import main
sys.exit(main())
