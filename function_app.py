import azure.functions as func
import json
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route="github")
def github(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Github webhook recieved')
    try:
        data = req.get_json()
        logging.info(json.dumps(data, indent = 2))
    
    except Exception as e:
        logging.info(f"Error reading json:{e}")


    
    return func.HttpResponse(
        "webhook recieved successfully",
            status_code=200
        )