#!/usr/bin/env python3
"""Print stats about Nginx logs stored in logs.nginx including top 10 IPs."""
from pymongo import MongoClient


def print_log_stats(nginx_collection):
    """Print log count, methods count, status checks, and top 10 IPs."""
    print("{} logs".format(nginx_collection.count_documents({})))
    print("Methods:")
    methods = ["GET", "POST", "PUT", "PATCH", "DELETE"]
    for method in methods:
        count = nginx_collection.count_documents({"method": method})
        print("\tmethod {}: {}".format(method, count))
    status_checks = nginx_collection.count_documents(
        {"method": "GET", "path": "/status"}
    )
    print("{} status check".format(status_checks))

    print("IPs:")
    pipeline = [
        {"$group": {"_id": "$ip", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 10},
    ]
    for entry in nginx_collection.aggregate(pipeline):
        print("\t{}: {}".format(entry.get("_id"), entry.get("count")))


if __name__ == "__main__":
    client = MongoClient("mongodb://127.0.0.1:27017")
    print_log_stats(client.logs.nginx)