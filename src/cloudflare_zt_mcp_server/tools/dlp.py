"""DLP (Data Loss Prevention) tools - profiles, entries, datasets, email rules."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_patch,
    api_delete,
)


def register_dlp_tools(mcp: FastMCP) -> None:

    # ── Profiles ──

    @mcp.tool()
    def list_dlp_profiles() -> str:
        """List all DLP profiles (predefined, custom, and integration)."""
        try:
            return api_get("dlp/profiles")
        except Exception as e:
            return f"Error listing DLP profiles: {e}"

    @mcp.tool()
    def get_dlp_profile(profile_id: str) -> str:
        """Get a single DLP profile."""
        try:
            return api_get(f"dlp/profiles/{profile_id}")
        except Exception as e:
            return f"Error getting DLP profile: {e}"

    @mcp.tool()
    def create_custom_dlp_profile(
        name: str,
        entries: list[dict[str, Any]],
        description: str | None = None,
        ocr_enabled: bool = False,
    ) -> str:
        """Create a custom DLP profile. Entries: [{name, enabled, pattern: {regex, validation}}]."""
        try:
            body: dict[str, Any] = {"name": name, "entries": entries}
            if description:
                body["description"] = description
            if ocr_enabled:
                body["ocr_enabled"] = True
            return api_post("dlp/profiles/custom", body)
        except Exception as e:
            return f"Error creating DLP profile: {e}"

    @mcp.tool()
    def update_custom_dlp_profile(
        profile_id: str, updates: dict[str, Any]
    ) -> str:
        """Update a custom DLP profile."""
        try:
            return api_put(f"dlp/profiles/custom/{profile_id}", updates)
        except Exception as e:
            return f"Error updating DLP profile: {e}"

    # ── Entries ──

    @mcp.tool()
    def list_dlp_entries() -> str:
        """List all DLP entries."""
        try:
            return api_get("dlp/entries")
        except Exception as e:
            return f"Error listing DLP entries: {e}"

    @mcp.tool()
    def get_dlp_entry(entry_id: str) -> str:
        """Get a single DLP entry."""
        try:
            return api_get(f"dlp/entries/{entry_id}")
        except Exception as e:
            return f"Error getting DLP entry: {e}"

    @mcp.tool()
    def create_dlp_entry(
        name: str,
        type: str,
        enabled: bool = True,
        pattern: dict[str, Any] | None = None,
        profiles: list[dict[str, Any]] | None = None,
    ) -> str:
        """Create a DLP entry. Types: custom, predefined, integration."""
        try:
            body: dict[str, Any] = {"name": name, "type": type, "enabled": enabled}
            if pattern:
                body["pattern"] = pattern
            if profiles:
                body["profiles"] = profiles
            return api_post("dlp/entries", body)
        except Exception as e:
            return f"Error creating DLP entry: {e}"

    @mcp.tool()
    def update_dlp_entry(entry_id: str, updates: dict[str, Any]) -> str:
        """Update a DLP entry."""
        try:
            return api_put(f"dlp/entries/{entry_id}", updates)
        except Exception as e:
            return f"Error updating DLP entry: {e}"

    @mcp.tool()
    def delete_dlp_entry(entry_id: str) -> str:
        """Delete a DLP entry."""
        try:
            return api_delete(f"dlp/entries/{entry_id}")
        except Exception as e:
            return f"Error deleting DLP entry: {e}"

    # ── Datasets ──

    @mcp.tool()
    def list_dlp_datasets() -> str:
        """List all DLP datasets (exact match data)."""
        try:
            return api_get("dlp/datasets")
        except Exception as e:
            return f"Error listing DLP datasets: {e}"

    @mcp.tool()
    def get_dlp_dataset(dataset_id: str) -> str:
        """Get a single DLP dataset."""
        try:
            return api_get(f"dlp/datasets/{dataset_id}")
        except Exception as e:
            return f"Error getting DLP dataset: {e}"

    @mcp.tool()
    def create_dlp_dataset(
        name: str,
        description: str | None = None,
        secret: bool = False,
    ) -> str:
        """Create a DLP dataset for exact data matching."""
        try:
            body: dict[str, Any] = {"name": name, "secret": secret}
            if description:
                body["description"] = description
            return api_post("dlp/datasets", body)
        except Exception as e:
            return f"Error creating DLP dataset: {e}"

    @mcp.tool()
    def update_dlp_dataset(dataset_id: str, updates: dict[str, Any]) -> str:
        """Update a DLP dataset (name, description)."""
        try:
            return api_put(f"dlp/datasets/{dataset_id}", updates)
        except Exception as e:
            return f"Error updating DLP dataset: {e}"

    @mcp.tool()
    def delete_dlp_dataset(dataset_id: str) -> str:
        """Delete a DLP dataset."""
        try:
            return api_delete(f"dlp/datasets/{dataset_id}")
        except Exception as e:
            return f"Error deleting DLP dataset: {e}"

    @mcp.tool()
    def create_dlp_dataset_version(dataset_id: str) -> str:
        """Create a new version of a DLP dataset for upload."""
        try:
            return api_post(f"dlp/datasets/{dataset_id}/upload")
        except Exception as e:
            return f"Error creating dataset version: {e}"

    # ── Pattern Validation ──

    @mcp.tool()
    def validate_dlp_pattern(regex: str, validation: str | None = None) -> str:
        """Validate a DLP regex pattern. Returns whether the pattern is valid."""
        try:
            body: dict[str, Any] = {"regex": regex}
            if validation:
                body["validation"] = validation
            return api_post("dlp/patterns/validate", body)
        except Exception as e:
            return f"Error validating DLP pattern: {e}"

    # ── Payload Logging ──

    @mcp.tool()
    def get_dlp_payload_log_settings() -> str:
        """Get DLP payload logging settings."""
        try:
            return api_get("dlp/payload_log")
        except Exception as e:
            return f"Error getting payload log settings: {e}"

    @mcp.tool()
    def update_dlp_payload_log_settings(public_key: str) -> str:
        """Update DLP payload logging settings with encryption public key."""
        try:
            return api_put("dlp/payload_log", {"public_key": public_key})
        except Exception as e:
            return f"Error updating payload log settings: {e}"

    # ── Email Rules ──

    @mcp.tool()
    def list_dlp_email_rules() -> str:
        """List all DLP email scanning rules."""
        try:
            return api_get("dlp/email/rules")
        except Exception as e:
            return f"Error listing email rules: {e}"

    @mcp.tool()
    def get_dlp_email_rule(rule_id: str) -> str:
        """Get a single DLP email scanning rule."""
        try:
            return api_get(f"dlp/email/rules/{rule_id}")
        except Exception as e:
            return f"Error getting email rule: {e}"

    @mcp.tool()
    def create_dlp_email_rule(
        name: str,
        action: dict[str, Any],
        conditions: list[dict[str, Any]],
        enabled: bool = True,
    ) -> str:
        """Create a DLP email scanning rule."""
        try:
            return api_post(
                "dlp/email/rules",
                {
                    "name": name,
                    "action": action,
                    "conditions": conditions,
                    "enabled": enabled,
                },
            )
        except Exception as e:
            return f"Error creating email rule: {e}"

    @mcp.tool()
    def update_dlp_email_rule(rule_id: str, updates: dict[str, Any]) -> str:
        """Update a DLP email scanning rule."""
        try:
            return api_put(f"dlp/email/rules/{rule_id}", updates)
        except Exception as e:
            return f"Error updating email rule: {e}"

    @mcp.tool()
    def delete_dlp_email_rule(rule_id: str) -> str:
        """Delete a DLP email scanning rule."""
        try:
            return api_delete(f"dlp/email/rules/{rule_id}")
        except Exception as e:
            return f"Error deleting email rule: {e}"

    # ── Email Account Mapping ──

    @mcp.tool()
    def get_dlp_email_account_mapping() -> str:
        """Get DLP email provider account mapping."""
        try:
            return api_get("dlp/email/account_mapping")
        except Exception as e:
            return f"Error getting email account mapping: {e}"

    @mcp.tool()
    def create_dlp_email_account_mapping(mapping: dict[str, Any]) -> str:
        """Create DLP email provider account mapping."""
        try:
            return api_post("dlp/email/account_mapping", mapping)
        except Exception as e:
            return f"Error creating email account mapping: {e}"

    # ── Limits ──

    @mcp.tool()
    def get_dlp_limits() -> str:
        """Get DLP account limits (max profiles, entries, datasets, etc.)."""
        try:
            return api_get("dlp/limits")
        except Exception as e:
            return f"Error getting DLP limits: {e}"
