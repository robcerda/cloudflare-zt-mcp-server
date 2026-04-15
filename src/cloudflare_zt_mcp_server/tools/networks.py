"""Network tools - routes, virtual networks, subnets, hostname routes."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_patch,
    api_delete,
)


def register_network_tools(mcp: FastMCP) -> None:

    # ── Network Routes ──

    @mcp.tool()
    def list_network_routes(
        tunnel_id: str | None = None,
        virtual_network_id: str | None = None,
        comment: str | None = None,
        is_deleted: bool = False,
        network_subset: str | None = None,
        network_superset: str | None = None,
        existed_at: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all private network routes. Filter by tunnel, virtual network, CIDR subnet/superset."""
        try:
            params: dict[str, Any] = {"is_deleted": is_deleted}
            if tunnel_id:
                params["tunnel_id"] = tunnel_id
            if virtual_network_id:
                params["virtual_network_id"] = virtual_network_id
            if comment:
                params["comment"] = comment
            if network_subset:
                params["network_subset"] = network_subset
            if network_superset:
                params["network_superset"] = network_superset
            if existed_at:
                params["existed_at"] = existed_at
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("teamnet/routes", params)
        except Exception as e:
            return f"Error listing network routes: {e}"

    @mcp.tool()
    def get_network_route(route_id: str) -> str:
        """Get a single network route."""
        try:
            return api_get(f"teamnet/routes/{route_id}")
        except Exception as e:
            return f"Error getting network route: {e}"

    @mcp.tool()
    def create_network_route(
        network: str,
        tunnel_id: str,
        comment: str | None = None,
        virtual_network_id: str | None = None,
    ) -> str:
        """Create a network route. Network is a CIDR (e.g. '10.0.0.0/8')."""
        try:
            body: dict[str, Any] = {"network": network, "tunnel_id": tunnel_id}
            if comment:
                body["comment"] = comment
            if virtual_network_id:
                body["virtual_network_id"] = virtual_network_id
            return api_post("teamnet/routes", body)
        except Exception as e:
            return f"Error creating network route: {e}"

    @mcp.tool()
    def update_network_route(route_id: str, updates: dict[str, Any]) -> str:
        """Update a network route (comment, network, tunnel_id, virtual_network_id)."""
        try:
            return api_patch(f"teamnet/routes/{route_id}", updates)
        except Exception as e:
            return f"Error updating network route: {e}"

    @mcp.tool()
    def delete_network_route(route_id: str) -> str:
        """Delete a network route."""
        try:
            return api_delete(f"teamnet/routes/{route_id}")
        except Exception as e:
            return f"Error deleting network route: {e}"

    @mcp.tool()
    def get_network_route_by_ip(ip: str, virtual_network_id: str | None = None) -> str:
        """Look up which network route handles a specific IP address."""
        try:
            params: dict[str, Any] = {}
            if virtual_network_id:
                params["virtual_network_id"] = virtual_network_id
            return api_get(f"teamnet/routes/ip/{ip}", params or None)
        except Exception as e:
            return f"Error getting route for IP: {e}"

    # ── Virtual Networks ──

    @mcp.tool()
    def list_virtual_networks(
        name: str | None = None,
        is_default: bool | None = None,
        is_deleted: bool = False,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all virtual networks (used to separate overlapping route spaces)."""
        try:
            params: dict[str, Any] = {"is_deleted": is_deleted}
            if name:
                params["name"] = name
            if is_default is not None:
                params["is_default"] = is_default
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("teamnet/virtual_networks", params)
        except Exception as e:
            return f"Error listing virtual networks: {e}"

    @mcp.tool()
    def get_virtual_network(virtual_network_id: str) -> str:
        """Get a single virtual network."""
        try:
            return api_get(f"teamnet/virtual_networks/{virtual_network_id}")
        except Exception as e:
            return f"Error getting virtual network: {e}"

    @mcp.tool()
    def create_virtual_network(
        name: str,
        comment: str | None = None,
        is_default: bool = False,
    ) -> str:
        """Create a virtual network for route isolation."""
        try:
            body: dict[str, Any] = {"name": name, "is_default": is_default}
            if comment:
                body["comment"] = comment
            return api_post("teamnet/virtual_networks", body)
        except Exception as e:
            return f"Error creating virtual network: {e}"

    @mcp.tool()
    def update_virtual_network(
        virtual_network_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a virtual network (name, comment, is_default)."""
        try:
            return api_patch(
                f"teamnet/virtual_networks/{virtual_network_id}", updates
            )
        except Exception as e:
            return f"Error updating virtual network: {e}"

    @mcp.tool()
    def delete_virtual_network(virtual_network_id: str) -> str:
        """Delete a virtual network."""
        try:
            return api_delete(f"teamnet/virtual_networks/{virtual_network_id}")
        except Exception as e:
            return f"Error deleting virtual network: {e}"

    # ── Subnets ──

    @mcp.tool()
    def list_subnets(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List all subnets."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("zerotrust/subnets", params or None)
        except Exception as e:
            return f"Error listing subnets: {e}"

    @mcp.tool()
    def create_warp_subnet(
        address: str,
        description: str | None = None,
    ) -> str:
        """Create a WARP subnet."""
        try:
            body: dict[str, Any] = {"address": address}
            if description:
                body["description"] = description
            return api_post("zerotrust/subnets/warp", body)
        except Exception as e:
            return f"Error creating WARP subnet: {e}"

    @mcp.tool()
    def get_warp_subnet(subnet_id: str) -> str:
        """Get a single WARP subnet."""
        try:
            return api_get(f"zerotrust/subnets/warp/{subnet_id}")
        except Exception as e:
            return f"Error getting WARP subnet: {e}"

    @mcp.tool()
    def update_warp_subnet(subnet_id: str, updates: dict[str, Any]) -> str:
        """Update a WARP subnet."""
        try:
            return api_patch(f"zerotrust/subnets/warp/{subnet_id}", updates)
        except Exception as e:
            return f"Error updating WARP subnet: {e}"

    @mcp.tool()
    def delete_warp_subnet(subnet_id: str) -> str:
        """Delete a WARP subnet."""
        try:
            return api_delete(f"zerotrust/subnets/warp/{subnet_id}")
        except Exception as e:
            return f"Error deleting WARP subnet: {e}"

    @mcp.tool()
    def update_cloudflare_source_subnet(
        address_family: str, updates: dict[str, Any]
    ) -> str:
        """Update Cloudflare source subnet. address_family: ipv4 or ipv6."""
        try:
            return api_patch(
                f"zerotrust/subnets/cloudflare_source/{address_family}", updates
            )
        except Exception as e:
            return f"Error updating Cloudflare source subnet: {e}"

    # ── Hostname Routes ──

    @mcp.tool()
    def list_hostname_routes(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List all hostname routes (private hostname resolution)."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("zerotrust/routes/hostname", params or None)
        except Exception as e:
            return f"Error listing hostname routes: {e}"

    @mcp.tool()
    def get_hostname_route(hostname_route_id: str) -> str:
        """Get a single hostname route."""
        try:
            return api_get(f"zerotrust/routes/hostname/{hostname_route_id}")
        except Exception as e:
            return f"Error getting hostname route: {e}"

    @mcp.tool()
    def create_hostname_route(
        hostname: str,
        tunnel_id: str,
        virtual_network_id: str | None = None,
    ) -> str:
        """Create a hostname route for private DNS resolution."""
        try:
            body: dict[str, Any] = {"hostname": hostname, "tunnel_id": tunnel_id}
            if virtual_network_id:
                body["virtual_network_id"] = virtual_network_id
            return api_post("zerotrust/routes/hostname", body)
        except Exception as e:
            return f"Error creating hostname route: {e}"

    @mcp.tool()
    def update_hostname_route(
        hostname_route_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a hostname route."""
        try:
            return api_patch(
                f"zerotrust/routes/hostname/{hostname_route_id}", updates
            )
        except Exception as e:
            return f"Error updating hostname route: {e}"

    @mcp.tool()
    def delete_hostname_route(hostname_route_id: str) -> str:
        """Delete a hostname route."""
        try:
            return api_delete(f"zerotrust/routes/hostname/{hostname_route_id}")
        except Exception as e:
            return f"Error deleting hostname route: {e}"
