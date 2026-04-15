"""Risk Scoring tools - user risk scores, behaviors, integrations."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_delete,
)


def register_risk_scoring_tools(mcp: FastMCP) -> None:

    # ── Risk Scoring ──

    @mcp.tool()
    def get_user_risk_score(user_id: str) -> str:
        """Get the risk score for a specific user."""
        try:
            return api_get(f"zt_risk_scoring/{user_id}")
        except Exception as e:
            return f"Error getting user risk score: {e}"

    @mcp.tool()
    def reset_user_risk_score(user_id: str) -> str:
        """Reset the risk score history for a user."""
        try:
            return api_post(f"zt_risk_scoring/{user_id}/reset")
        except Exception as e:
            return f"Error resetting user risk score: {e}"

    # ── Risk Behaviors ──

    @mcp.tool()
    def list_risk_behaviors() -> str:
        """List all risk behavior configurations."""
        try:
            return api_get("zt_risk_scoring/behaviors")
        except Exception as e:
            return f"Error listing risk behaviors: {e}"

    @mcp.tool()
    def update_risk_behaviors(behaviors: dict[str, Any]) -> str:
        """Update risk behavior configurations (enable/disable behaviors and set risk levels)."""
        try:
            return api_put("zt_risk_scoring/behaviors", behaviors)
        except Exception as e:
            return f"Error updating risk behaviors: {e}"

    # ── Risk Summary ──

    @mcp.tool()
    def get_risk_summary() -> str:
        """Get an overall risk summary for the account."""
        try:
            return api_get("zt_risk_scoring/summary")
        except Exception as e:
            return f"Error getting risk summary: {e}"

    # ── Risk Integrations ──

    @mcp.tool()
    def list_risk_integrations() -> str:
        """List all risk scoring integrations."""
        try:
            return api_get("zt_risk_scoring/integrations")
        except Exception as e:
            return f"Error listing risk integrations: {e}"

    @mcp.tool()
    def get_risk_integration(integration_id: str) -> str:
        """Get a single risk scoring integration."""
        try:
            return api_get(f"zt_risk_scoring/integrations/{integration_id}")
        except Exception as e:
            return f"Error getting risk integration: {e}"

    @mcp.tool()
    def create_risk_integration(
        integration_type: str,
        tenant_url: str,
        reference_id: str | None = None,
    ) -> str:
        """Create a risk scoring integration."""
        try:
            body: dict[str, Any] = {
                "integration_type": integration_type,
                "tenant_url": tenant_url,
            }
            if reference_id:
                body["reference_id"] = reference_id
            return api_post("zt_risk_scoring/integrations", body)
        except Exception as e:
            return f"Error creating risk integration: {e}"

    @mcp.tool()
    def update_risk_integration(
        integration_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a risk scoring integration."""
        try:
            return api_put(
                f"zt_risk_scoring/integrations/{integration_id}", updates
            )
        except Exception as e:
            return f"Error updating risk integration: {e}"

    @mcp.tool()
    def delete_risk_integration(integration_id: str) -> str:
        """Delete a risk scoring integration."""
        try:
            return api_delete(f"zt_risk_scoring/integrations/{integration_id}")
        except Exception as e:
            return f"Error deleting risk integration: {e}"

    @mcp.tool()
    def get_risk_integration_by_reference(reference_id: str) -> str:
        """Get a risk scoring integration by its reference ID."""
        try:
            return api_get(
                f"zt_risk_scoring/integrations/reference_id/{reference_id}"
            )
        except Exception as e:
            return f"Error getting risk integration by reference: {e}"
