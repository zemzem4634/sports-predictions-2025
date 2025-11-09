#!/bin/bash
curl -X POST "https://sports-predictions-2025.onrender.com/tasks/fetch-and-train" -H "X-API-KEY: $ADMIN_API_KEY"
