from mlflow import MlflowClient
import mlflow, pandas as pd

mlflow.set_tracking_uri('[link removed]')
c = MlflowClient()

c.set_registered_model_alias('fraude', 'staging', 2)
c.set_registered_model_alias('fraude-tp1', 'production', 1)

X = pd.DataFrame([{'montant': 8500, 'anciennete': 3, 'freq_24h': 9, 'nuit': 1}])
print('servi (prod v1):', mlflow.pyfunc.load_model('models:/fraude@production').predict(X))

c.set_registered_model_alias('fraude', 'production', 2)
print('servi (rollback v2):', mlflow.pyfunc.load_model('models:/fraude@production').predict(X))
