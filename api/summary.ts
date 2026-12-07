import { readFileSync } from "node:fs";
import { createServer } from "node:http";

interface Summary {
  total_gbp: number;
  total_discount_gbp: number;
  high_risk: number;
}

function readSummary(path = "out/summary.csv"): Summary {
  const [, ...lines] = readFileSync(path, "utf8").trim().split("\n");
  return lines.reduce(
    (acc, line) => {
      const [, total_gbp, total_discount_gbp, high_risk] = line.split(",");
      return {
        total_gbp: acc.total_gbp + Number(total_gbp),
        total_discount_gbp: acc.total_discount_gbp + Number(total_discount_gbp),
        high_risk: acc.high_risk + Number(high_risk),
      };
    },
    { total_gbp: 0, total_discount_gbp: 0, high_risk: 0 },
  );
}

createServer((req, res) => {
  if (req.method === "GET" && req.url === "/api/summary") {
    res.setHeader("content-type", "application/json");
    res.end(JSON.stringify(readSummary()));
    return;
  }
  res.statusCode = 404;
  res.end();
}).listen(8080);
