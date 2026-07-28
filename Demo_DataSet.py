from google.cloud import bigquery
#connect to client
clint =bigquery.Client()
#assign DatasetName
dataset_name= rudra-gcp-data-engineer.pythonDataset

dataset_ref=bigquery.Dataset(dataset_name)
dataset_ref.location = "US" 

#5. Send the request to the BigQuery API
try:
    dataset = client.create_dataset(dataset_ref, timeout=30)
    print("Dataset {} 
    successfully created in {}".format(dataset,dataset_ref.location))
except Exception as e:
    print("Failed to create dataset:{}".format(e))



