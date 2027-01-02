#!/bin/bash
curl --fail -X POST -u "mallinath:115c4e3f5b65b269d51e115055c26b7fea" \
  "http://localhost:8080/job/SauceDemo-Playwright/buildWithParameters" \
  && echo "Build triggered: http://localhost:8080/job/SauceDemo-Playwright/"