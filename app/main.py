import time
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse, PlainTextResponse #transforma la respuesta para que sea mas sencillo de enviar
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from metrics import REQUEST_COUNT, REQUEST_LATENCY

app = FastAPI(title="mini-hse", version="1.0.0") #define la api

@app.middleware("http") #se ejecuta antes de ejecutar el metodo, sirve para hacer validaciones
async def metrics_middleware(request: Request, call_next):
    start = time.perf_counter()  #toma el tiempo cuando entra una peticion y cuando sale para devolver una metrica
    response: Response = await call_next(request)
    elapsed = time.perf_counter() - start #calcula el lapso de tiempo que tardo la peticion
    
    endpoint = request.url.path
    REQUEST_LATENCY.labels(endpoint=endpoint).observe(elapsed)
    REQUEST_COUNT.labels(
        method=request.method, endpoint=endpoint, http_status=response.status_code
    ).inc()

    return response
#define endpoints
@app.get("/health")
async def health():
    return {"status": "ok"} #sale de la peticion
@app.get("/metrics")
async def metrics():
    data = generate_latest()
    return PlainTextResponse(data, media_type=CONTENT_TYPE_LATEST)
@app.get("/hello")
async def hello(name: str = "world"):
    return JSONResponse({"message": f"Hello, {name}!"})