"""Connectivity settings tools."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import api_get, api_patch


def register_connectivity_tools(mcp: FastMCP) -> None:

    @mcp.tool()
    def get_connectivity_settings() -> str:
        """Get Zero Trust connectivity settings (ICMP proxy, WARP-to-WARP, etc.)."""
        try:
            return api_get("zerotrust/connectivity_settings")
        except Exception as e:
            return f"Error getting connectivity settings: {e}"

    @mcp.tool()
    def update_connectivity_settings(updates: dict[str, Any]) -> str:
        """Update Zero Trust connectivity settings. Fields: icmp_proxy_enabled, offramp_warp_enabled."""
        try:
            return api_patch("zerotrust/connectivity_settings", updates)
        except Exception as e:
            return f"Error updating connectivity settings: {e}"
