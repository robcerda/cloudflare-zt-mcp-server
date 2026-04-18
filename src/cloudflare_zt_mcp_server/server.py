"""Cloudflare Zero Trust MCP Server - main entry point."""

import json
import logging
import os

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import _get_config, api_get
from cloudflare_zt_mcp_server.tools.access import register_access_tools
from cloudflare_zt_mcp_server.tools.gateway import register_gateway_tools
from cloudflare_zt_mcp_server.tools.tunnels import register_tunnel_tools
from cloudflare_zt_mcp_server.tools.devices import register_device_tools
from cloudflare_zt_mcp_server.tools.dex import register_dex_tools
from cloudflare_zt_mcp_server.tools.dlp import register_dlp_tools
from cloudflare_zt_mcp_server.tools.networks import register_network_tools
from cloudflare_zt_mcp_server.tools.risk_scoring import register_risk_scoring_tools
from cloudflare_zt_mcp_server.tools.connectivity import register_connectivity_tools
from cloudflare_zt_mcp_server.tools.logging import register_logging_tools

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

mcp = FastMCP("Cloudflare Zero Trust MCP Server")


@mcp.tool()
def check_authentication() -> str:
    """Check if Cloudflare API credentials are configured and valid."""
    try:
        token, account_id = _get_config()
        result = api_get("gateway")
        return json.dumps(
            {
                "status": "authenticated",
                "account_id": account_id,
                "gateway_info": json.loads(result),
            },
            indent=2,
        )
    except RuntimeError as e:
        return json.dumps(
            {
                "status": "not_configured",
                "error": str(e),
                "setup_instructions": {
                    "step_1": "Create an API token at https://dash.cloudflare.com/profile/api-tokens",
                    "step_2": "Grant the token permissions for Account > Zero Trust > Edit",
                    "step_3": "Set CLOUDFLARE_API_TOKEN environment variable",
                    "step_4": "Set CLOUDFLARE_ACCOUNT_ID environment variable (find it in your dashboard URL)",
                },
            },
            indent=2,
        )
    except Exception as e:
        return json.dumps(
            {"status": "error", "error": str(e)},
            indent=2,
        )


register_access_tools(mcp)
register_gateway_tools(mcp)
register_tunnel_tools(mcp)
register_device_tools(mcp)
register_dex_tools(mcp)
register_dlp_tools(mcp)
register_network_tools(mcp)
register_risk_scoring_tools(mcp)
register_connectivity_tools(mcp)
register_logging_tools(mcp)

app = mcp


def main() -> None:
    """Main entry point for the server."""
    logger.info("Starting Cloudflare Zero Trust MCP Server...")
    try:
        mcp.run()
    except Exception as e:
        logger.error(f"Failed to run server: {e}")
        raise


if __name__ == "__main__":
    main()
