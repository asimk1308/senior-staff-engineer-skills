import express from "express";

const ORDERS = process.env.ORDERS_URL ?? "http://orders:8000";
const app = express();
app.use(express.json());

app.post("/api/checkout", async (req, res) => {
  const answer = await fetch(`${ORDERS}/orders`, {
    method: "POST",
    headers: { "content-type": "application/json", "x-customer": req.header("x-customer") },
    body: JSON.stringify(req.body),
    signal: AbortSignal.timeout(2000),
  });
  res.status(answer.status).json(await answer.json());
});

app.listen(3000);
