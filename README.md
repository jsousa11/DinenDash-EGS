# DinenDash

Food delivery platform split into microservices, built as a group project at the University of Aveiro. Customers browse stores, order and follow the delivery on a map; couriers see their deliveries in their own app.

![Stores](docs/stores.jpg)
![Menu](docs/menu.jpg)

## How it fits together

| Part | What it does | Built with |
|---|---|---|
| `auth-service` | Sign up, login and tokens | FastAPI, MongoDB, JWT |
| `payment-service` | Creates payments and tracks their status | FastAPI, MongoDB |
| `route-optimization-service` | Finds the route between two points with A*, taking traffic into account | FastAPI |
| `tracking-service` | Deliveries and live courier location, sent through RabbitMQ | FastAPI, RabbitMQ, MongoDB |
| `front-end/client` | Customer app: stores, menu, checkout and delivery map | React, Vite, Leaflet |
| `front-end/courier` | Courier app: the list of deliveries and updating their status | React, Vite |

Traefik sits in front and sends each path (`/auth`, `/routes`, `/tracking`, `/client`, `/courier`) to the right service.

## Run it locally

You need Docker.

```bash
docker compose up --build
```

Then open:

- Customer app: http://localhost/client
- Courier app: http://localhost/courier
- Traefik dashboard: http://localhost:8080
- RabbitMQ: http://localhost:15672 (guest / guest)

Each service also has its API docs at `/docs` (for example http://localhost/routes/docs).

## Kubernetes

`deployment.yaml`, `ingress.yaml`, `configmap.yaml` and `storage.yaml` deploy the same services to a cluster, with Traefik as the ingress and cert-manager (`clusterissuer.yaml`) for HTTPS.
