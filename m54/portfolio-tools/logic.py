"""Tool server: your graded code. Run `python logic.py` and type JSON-RPC requests, one per line.

An MCP-style server for a bike shop: three tools over a small inventory, one resource, a confirmation gate on the
only tool that changes anything, and a stdio loop. The grader plays the client, in process. Keep the names:
Server, build_server, serve, INVENTORY.
"""
import copy
import json
import sys

PROTOCOL_VERSION = "2025-06-18"

INVENTORY = {
    "BK-100": {"name": "Gravel Explorer", "type": "gravel", "price": 1450, "stock": 3},
    "BK-200": {"name": "City Glide", "type": "city", "price": 690, "stock": 0},
    "BK-300": {"name": "Trail Hawk", "type": "mountain", "price": 2100, "stock": 5},
    "BK-400": {"name": "Gravel Sprint", "type": "gravel", "price": 1180, "stock": 1},
    "BK-500": {"name": "Commuter Lite", "type": "city", "price": 540, "stock": 7},
}
STORE_HOURS = "Mon to Fri 9:00 to 18:00, Sat 10:00 to 16:00, closed Sunday."


class Server:
    """Paste your Server class from the Module 54 assignment here (tool, resource and handle), then adapt it:
    tool results that aren't strings should be sent as JSON text."""

    def __init__(self, name):
        self.name, self.tools, self.resources = name, {}, {}

    def tool(self, name, description, params, fn, required=(), needs_confirmation=False):
        self.tools[name] = dict(description=description, params=params, fn=fn, required=list(required),
                                needs_confirmation=needs_confirmation)

    def resource(self, uri, text, name=""):
        self.resources[uri] = {"uri": uri, "name": name or uri, "text": text}

    def handle(self, request):
        return {"jsonrpc": "2.0", "id": request.get("id"), "error": {"code": -32601, "message": "not written yet"}}


def build_server(inventory=None):
    """The bike-shop server. Uses its own copy of the inventory so tests start clean."""
    inv = copy.deepcopy(inventory if inventory is not None else INVENTORY)
    holds = []

    def check_stock(sku):
        """{"sku", "name", "in_stock"}; raise for an unknown SKU."""
        return {}

    def find_products(query, max_price=None):
        """Products whose name contains the query or whose type equals it, at or under max_price, cheapest first."""
        return []

    def place_hold(sku, customer):
        """Take one unit out of stock and return {"hold_id", "sku", "customer"}. Refuse unknown or out-of-stock SKUs."""
        return {}

    s = Server("bike-shop")
    s.tool("check_stock", "How many of one product (by SKU, like BK-100) are in stock", {"sku": "string"},
           check_stock, required=["sku"])
    s.tool("find_products", "Search products by name or type (gravel, city, mountain), optionally under a price",
           {"query": "string", "max_price": "number"}, find_products, required=["query"])
    s.tool("place_hold", "Hold one unit of a product in store for a customer for 48 hours (changes stock)",
           {"sku": "string", "customer": "string"}, place_hold, required=["sku", "customer"], needs_confirmation=True)
    s.resource("help://store-hours", STORE_HOURS, name="Store hours")
    s.inventory, s.holds = inv, holds
    return s


def serve(server, in_stream=sys.stdin, out_stream=sys.stdout):
    """Read one JSON request per line, write one JSON response per line. Blank lines are skipped; a line that
    isn't JSON gets error -32700 with id null. Debug output goes to stderr, never stdout."""
    for line in in_stream:
        print("got", line)


if __name__ == "__main__":
    serve(build_server())
