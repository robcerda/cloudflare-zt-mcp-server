"""Tunnel tools - Cloudflare Tunnels, configurations, connections."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_patch,
    api_delete,
)


def register_tunnel_tools(mcp: FastMCP) -> None:

    # ── Cloudflare Tunnels ──

    @mcp.tool()
    def list_tunnels(
        name: str | None = None,
        is_deleted: bool = False,
        status: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all Cloudflare Tunnels. Status: inactive, degraded, healthy, down."""
        try:
            params: dict[str, Any] = {"is_deleted": is_deleted}
            if name:
                params["name"] = name
            if status:
                params["status"] = status
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("cfd_tunnel", params)
        except Exception as e:
            return f"Error listing tunnels: {e}"

    @mcp.tool()
    def get_tunnel(tunnel_id: str) -> str:
        """Get a single Cloudflare Tunnel."""
        try:
            return api_get(f"cfd_tunnel/{tunnel_id}")
        except Exception as e:
            return f"Error getting tunnel: {e}"

    @mcp.tool()
    def create_tunnel(name: str, tunnel_secret: str | None = None, config_src: str = "cloudflare") -> str:
        """Create a new Cloudflare Tunnel. config_src: cloudflare (remotely managed) or local."""
        try:
            body: dict[str, Any] = {"name": name, "config_src": config_src}
            if tunnel_secret:
                body["tunnel_secret"] = tunnel_secret
            return api_post("cfd_tunnel", body)
        except Exception as e:
            return f"Error creating tunnel: {e}"

    @mcp.tool()
    def update_tunnel(tunnel_id: str, name: str | None = None) -> str:
        """Update a Cloudflare Tunnel (rename)."""
        try:
            body: dict[str, Any] = {}
            if name:
                body["name"] = name
            return api_patch(f"cfd_tunnel/{tunnel_id}", body)
        except Exception as e:
            return f"Error updating tunnel: {e}"

    @mcp.tool()
    def delete_tunnel(tunnel_id: str) -> str:
        """Delete a Cloudflare Tunnel. The tunnel must have no active connections."""
        try:
            return api_delete(f"cfd_tunnel/{tunnel_id}")
        except Exception as e:
            return f"Error deleting tunnel: {e}"

    # ── Tunnel Configuration ──

    @mcp.tool()
    def get_tunnel_configuration(tunnel_id: str) -> str:
        """Get the configuration for a remotely-managed Cloudflare Tunnel."""
        try:
            return api_get(f"cfd_tunnel/{tunnel_id}/configurations")
        except Exception as e:
            return f"Error getting tunnel configuration: {e}"

    @mcp.tool()
    def update_tunnel_configuration(
        tunnel_id: str, config: dict[str, Any]
    ) -> str:
        """Update tunnel configuration. Config includes ingress rules, originRequest settings, and warp-routing."""
        try:
            return api_put(
                f"cfd_tunnel/{tunnel_id}/configurations", {"config": config}
            )
        except Exception as e:
            return f"Error updating tunnel configuration: {e}"

    # ── Tunnel Connections ──

    @mcp.tool()
    def get_tunnel_connections(tunnel_id: str) -> str:
        """Get active connections for a Cloudflare Tunnel."""
        try:
            return api_get(f"cfd_tunnel/{tunnel_id}/connections")
        except Exception as e:
            return f"Error getting tunnel connections: {e}"

    @mcp.tool()
    def delete_tunnel_connections(tunnel_id: str) -> str:
        """Remove/clean up connections for a Cloudflare Tunnel."""
        try:
            return api_delete(f"cfd_tunnel/{tunnel_id}/connections")
        except Exception as e:
            return f"Error deleting tunnel connections: {e}"

    # ── Tunnel Token ──

    @mcp.tool()
    def get_tunnel_token(tunnel_id: str) -> str:
        """Get the token for a Cloudflare Tunnel (used to run cloudflared)."""
        try:
            return api_get(f"cfd_tunnel/{tunnel_id}/token")
        except Exception as e:
            return f"Error getting tunnel token: {e}"

    # ── All Tunnels (legacy + cfd) ──

    @mcp.tool()
    def list_all_tunnels(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List all tunnel types (Cloudflare and legacy Argo tunnels)."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("tunnels", params or None)
        except Exception as e:
            return f"Error listing all tunnels: {e}"
