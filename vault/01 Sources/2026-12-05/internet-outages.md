---
type: "L1-source"
source: "Cloudflare Radar (internet outages & traffic anomalies)"
source_key: "internet-outages"
endpoint: "/api/infrastructure/v1/list-internet-outages"
retrieved: "2026-12-05T15:30:03Z"
license: "API-ToS-derived"
attribution: "Data: Cloudflare Radar via WorldMonitor (api.worldmonitor.app)"
---

# Cloudflare Radar (internet outages & traffic anomalies)

> L1 source pull — `internet-outages` from `/api/infrastructure/v1/list-internet-outages` at 2026-12-05T15:30:03Z. Verbatim transform; never edit by hand.

| field | value |
| --- | --- |
| outages | [{"categories": ["Cloudflare Radar", "POWER OUTAGE", "NATIONWIDE"], "cause": "POWER_OUTAGE", "country": "Côte d'Ivoire", "description": "An incident on the high-voltage grid disrupted power in Abidjan and other areas, causing a significant drop in Internet traffic across Côte d'Ivoire.", "detectedAt": 1795447800000, "endedAt": 1795459500000, "id": "cf-1754", "link": "https://x.com/CloudflareRadar/status/2124925847068917811", "location": {"latitude": 7.54, "longitude": -5.55}, "outageType": "NATIONWIDE", "region": "", "severity": "OUTAGE_SEVERITY_TOTAL", "title": "Internet disruption in Côte d'Ivoire"}, {"categories": ["Cloudflare Radar", "TECHNICAL PROBLEM", "NATIONWIDE"], "cause": "TECHNICAL_PROBLEM", "country": "Pakistan", "description": "A fault on the SEA-ME-WE 5 submarine cable off Pakistan's coast caused a drop in Internet traffic across Pakistan", "detectedAt": 1795005000000, "endedAt": 1795161600000, "id": "cf-1751", "link": "https://x.com/CloudflareRadar/status/2123214677220217086", "location": {"latitude": 30.38, "longitude": 69.35}, "outageType": "NATIONWIDE", "region": "", "severity": "OUTAGE_SEVERITY_TOTAL", "title": "Internet disruption in Pakistan"}, {"categories": ["Cloudflare Radar", "POWER OUTAGE", "REGIONAL"], "cause": "POWER_OUTAGE", "country": "Ukraine", "description": "Russian strikes on energy infrastructure caused power outages that significantly reduced Internet traffic from Ukraine's Dnipropetrovsk Oblast.", "detectedAt": 1794107700000, "endedAt": 1794171600000, "id": "cf-1748", "link": "https://x.com/CloudflareRadar/status/2119759535682535615", "location": {"latitude": 48.38, "longitude": 31.17}, "outageType": "REGIONAL", "region": "", "severity": "OUTAGE_SEVERITY_MAJOR", "title": "Internet disruption in Ukraine"}] |
| fetchedAt | 1796483783821 |
