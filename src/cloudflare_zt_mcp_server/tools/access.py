"""Access tools - applications, policies, groups, service tokens, identity providers, etc."""

import json
from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import (
    api_get,
    api_post,
    api_put,
    api_patch,
    api_delete,
)


def register_access_tools(mcp: FastMCP) -> None:

    # ── Applications ──

    @mcp.tool()
    def list_access_applications(
        name: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all Access applications."""
        try:
            params: dict[str, Any] = {}
            if name:
                params["name"] = name
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("access/apps", params or None)
        except Exception as e:
            return f"Error listing access applications: {e}"

    @mcp.tool()
    def get_access_application(app_id: str) -> str:
        """Get a single Access application by ID."""
        try:
            return api_get(f"access/apps/{app_id}")
        except Exception as e:
            return f"Error getting access application: {e}"

    @mcp.tool()
    def create_access_application(
        name: str,
        domain: str,
        type: str = "self_hosted",
        session_duration: str = "24h",
        auto_redirect_to_identity: bool = False,
        allowed_idps: list[str] | None = None,
        cors_headers: dict[str, Any] | None = None,
        custom_deny_message: str | None = None,
        custom_deny_url: str | None = None,
        enable_binding_cookie: bool = False,
        http_only_cookie_attribute: bool = True,
        logo_url: str | None = None,
        same_site_cookie_attribute: str | None = None,
        service_auth_401_redirect: bool = False,
        skip_interstitial: bool = False,
        app_launcher_visible: bool = True,
    ) -> str:
        """Create a new Access application. Types: self_hosted, saas, ssh, vnc, bookmark, app_launcher, warp, biso, dash_sso."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "domain": domain,
                "type": type,
                "session_duration": session_duration,
                "auto_redirect_to_identity": auto_redirect_to_identity,
                "enable_binding_cookie": enable_binding_cookie,
                "http_only_cookie_attribute": http_only_cookie_attribute,
                "service_auth_401_redirect": service_auth_401_redirect,
                "skip_interstitial": skip_interstitial,
                "app_launcher_visible": app_launcher_visible,
            }
            if allowed_idps:
                body["allowed_idps"] = allowed_idps
            if cors_headers:
                body["cors_headers"] = cors_headers
            if custom_deny_message:
                body["custom_deny_message"] = custom_deny_message
            if custom_deny_url:
                body["custom_deny_url"] = custom_deny_url
            if logo_url:
                body["logo_url"] = logo_url
            if same_site_cookie_attribute:
                body["same_site_cookie_attribute"] = same_site_cookie_attribute
            return api_post("access/apps", body)
        except Exception as e:
            return f"Error creating access application: {e}"

    @mcp.tool()
    def update_access_application(app_id: str, updates: dict[str, Any]) -> str:
        """Update an Access application. Pass any fields to update (name, domain, session_duration, etc.)."""
        try:
            return api_put(f"access/apps/{app_id}", updates)
        except Exception as e:
            return f"Error updating access application: {e}"

    @mcp.tool()
    def delete_access_application(app_id: str) -> str:
        """Delete an Access application."""
        try:
            return api_delete(f"access/apps/{app_id}")
        except Exception as e:
            return f"Error deleting access application: {e}"

    @mcp.tool()
    def revoke_access_application_tokens(app_id: str) -> str:
        """Revoke all tokens for an Access application."""
        try:
            return api_post(f"access/apps/{app_id}/revoke_tokens")
        except Exception as e:
            return f"Error revoking application tokens: {e}"

    # ── Reusable Policies ──

    @mcp.tool()
    def list_access_policies(
        page: int | None = None, per_page: int | None = None
    ) -> str:
        """List all reusable Access policies."""
        try:
            params: dict[str, Any] = {}
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("access/policies", params or None)
        except Exception as e:
            return f"Error listing access policies: {e}"

    @mcp.tool()
    def get_access_policy(policy_id: str) -> str:
        """Get a single reusable Access policy."""
        try:
            return api_get(f"access/policies/{policy_id}")
        except Exception as e:
            return f"Error getting access policy: {e}"

    @mcp.tool()
    def create_access_policy(
        name: str,
        decision: str,
        include: list[dict[str, Any]],
        exclude: list[dict[str, Any]] | None = None,
        require: list[dict[str, Any]] | None = None,
        purpose_justification_required: bool = False,
        purpose_justification_prompt: str | None = None,
        approval_required: bool = False,
        approval_groups: list[dict[str, Any]] | None = None,
        session_duration: str | None = None,
    ) -> str:
        """Create a reusable Access policy. Decision: allow, deny, non_identity, bypass. Include/exclude/require are rule arrays with group, email, ip, etc."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "decision": decision,
                "include": include,
            }
            if exclude:
                body["exclude"] = exclude
            if require:
                body["require"] = require
            if purpose_justification_required:
                body["purpose_justification_required"] = True
            if purpose_justification_prompt:
                body["purpose_justification_prompt"] = purpose_justification_prompt
            if approval_required:
                body["approval_required"] = True
            if approval_groups:
                body["approval_groups"] = approval_groups
            if session_duration:
                body["session_duration"] = session_duration
            return api_post("access/policies", body)
        except Exception as e:
            return f"Error creating access policy: {e}"

    @mcp.tool()
    def update_access_policy(policy_id: str, updates: dict[str, Any]) -> str:
        """Update a reusable Access policy."""
        try:
            return api_put(f"access/policies/{policy_id}", updates)
        except Exception as e:
            return f"Error updating access policy: {e}"

    @mcp.tool()
    def delete_access_policy(policy_id: str) -> str:
        """Delete a reusable Access policy."""
        try:
            return api_delete(f"access/policies/{policy_id}")
        except Exception as e:
            return f"Error deleting access policy: {e}"

    # ── Groups ──

    @mcp.tool()
    def list_access_groups(
        name: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all Access groups."""
        try:
            params: dict[str, Any] = {}
            if name:
                params["name"] = name
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("access/groups", params or None)
        except Exception as e:
            return f"Error listing access groups: {e}"

    @mcp.tool()
    def get_access_group(group_id: str) -> str:
        """Get a single Access group."""
        try:
            return api_get(f"access/groups/{group_id}")
        except Exception as e:
            return f"Error getting access group: {e}"

    @mcp.tool()
    def create_access_group(
        name: str,
        include: list[dict[str, Any]],
        exclude: list[dict[str, Any]] | None = None,
        require: list[dict[str, Any]] | None = None,
    ) -> str:
        """Create an Access group. Include/exclude/require are rule arrays (e.g. [{'email': {'email': 'user@example.com'}}])."""
        try:
            body: dict[str, Any] = {"name": name, "include": include}
            if exclude:
                body["exclude"] = exclude
            if require:
                body["require"] = require
            return api_post("access/groups", body)
        except Exception as e:
            return f"Error creating access group: {e}"

    @mcp.tool()
    def update_access_group(group_id: str, updates: dict[str, Any]) -> str:
        """Update an Access group."""
        try:
            return api_put(f"access/groups/{group_id}", updates)
        except Exception as e:
            return f"Error updating access group: {e}"

    @mcp.tool()
    def delete_access_group(group_id: str) -> str:
        """Delete an Access group."""
        try:
            return api_delete(f"access/groups/{group_id}")
        except Exception as e:
            return f"Error deleting access group: {e}"

    # ── Service Tokens ──

    @mcp.tool()
    def list_access_service_tokens() -> str:
        """List all Access service tokens."""
        try:
            return api_get("access/service_tokens")
        except Exception as e:
            return f"Error listing service tokens: {e}"

    @mcp.tool()
    def get_access_service_token(service_token_id: str) -> str:
        """Get a single Access service token."""
        try:
            return api_get(f"access/service_tokens/{service_token_id}")
        except Exception as e:
            return f"Error getting service token: {e}"

    @mcp.tool()
    def create_access_service_token(
        name: str, duration: str = "8760h"
    ) -> str:
        """Create an Access service token. Returns client_id and client_secret (secret shown only once)."""
        try:
            return api_post(
                "access/service_tokens", {"name": name, "duration": duration}
            )
        except Exception as e:
            return f"Error creating service token: {e}"

    @mcp.tool()
    def update_access_service_token(
        service_token_id: str, name: str | None = None, duration: str | None = None
    ) -> str:
        """Update an Access service token."""
        try:
            body: dict[str, Any] = {}
            if name:
                body["name"] = name
            if duration:
                body["duration"] = duration
            return api_put(f"access/service_tokens/{service_token_id}", body)
        except Exception as e:
            return f"Error updating service token: {e}"

    @mcp.tool()
    def delete_access_service_token(service_token_id: str) -> str:
        """Delete an Access service token."""
        try:
            return api_delete(f"access/service_tokens/{service_token_id}")
        except Exception as e:
            return f"Error deleting service token: {e}"

    @mcp.tool()
    def refresh_access_service_token(service_token_id: str) -> str:
        """Refresh the expiration of an Access service token."""
        try:
            return api_post(f"access/service_tokens/{service_token_id}/refresh")
        except Exception as e:
            return f"Error refreshing service token: {e}"

    @mcp.tool()
    def rotate_access_service_token(service_token_id: str) -> str:
        """Rotate an Access service token (generates new client_secret)."""
        try:
            return api_post(f"access/service_tokens/{service_token_id}/rotate")
        except Exception as e:
            return f"Error rotating service token: {e}"

    # ── Certificates (mTLS) ──

    @mcp.tool()
    def list_access_certificates() -> str:
        """List all mTLS certificates."""
        try:
            return api_get("access/certificates")
        except Exception as e:
            return f"Error listing certificates: {e}"

    @mcp.tool()
    def get_access_certificate(certificate_id: str) -> str:
        """Get a single mTLS certificate."""
        try:
            return api_get(f"access/certificates/{certificate_id}")
        except Exception as e:
            return f"Error getting certificate: {e}"

    @mcp.tool()
    def create_access_certificate(
        name: str, certificate: str, associated_hostnames: list[str] | None = None
    ) -> str:
        """Add an mTLS root certificate. Provide the PEM-encoded certificate."""
        try:
            body: dict[str, Any] = {"name": name, "certificate": certificate}
            if associated_hostnames:
                body["associated_hostnames"] = associated_hostnames
            return api_post("access/certificates", body)
        except Exception as e:
            return f"Error creating certificate: {e}"

    @mcp.tool()
    def update_access_certificate(
        certificate_id: str, updates: dict[str, Any]
    ) -> str:
        """Update an mTLS certificate (name, associated_hostnames)."""
        try:
            return api_put(f"access/certificates/{certificate_id}", updates)
        except Exception as e:
            return f"Error updating certificate: {e}"

    @mcp.tool()
    def delete_access_certificate(certificate_id: str) -> str:
        """Delete an mTLS certificate."""
        try:
            return api_delete(f"access/certificates/{certificate_id}")
        except Exception as e:
            return f"Error deleting certificate: {e}"

    @mcp.tool()
    def get_access_mtls_hostname_settings() -> str:
        """Get mTLS authentication hostname settings."""
        try:
            return api_get("access/certificates/settings")
        except Exception as e:
            return f"Error getting mTLS hostname settings: {e}"

    @mcp.tool()
    def update_access_mtls_hostname_settings(settings: list[dict[str, Any]]) -> str:
        """Update mTLS authentication hostname settings."""
        try:
            return api_put("access/certificates/settings", {"settings": settings})
        except Exception as e:
            return f"Error updating mTLS hostname settings: {e}"

    # ── Custom Pages ──

    @mcp.tool()
    def list_access_custom_pages() -> str:
        """List all Access custom pages."""
        try:
            return api_get("access/custom_pages")
        except Exception as e:
            return f"Error listing custom pages: {e}"

    @mcp.tool()
    def get_access_custom_page(custom_page_id: str) -> str:
        """Get a single Access custom page."""
        try:
            return api_get(f"access/custom_pages/{custom_page_id}")
        except Exception as e:
            return f"Error getting custom page: {e}"

    @mcp.tool()
    def create_access_custom_page(
        name: str, type: str, custom_html: str
    ) -> str:
        """Create an Access custom page. Types: identity_denied, forbidden."""
        try:
            return api_post(
                "access/custom_pages",
                {"name": name, "type": type, "custom_html": custom_html},
            )
        except Exception as e:
            return f"Error creating custom page: {e}"

    @mcp.tool()
    def update_access_custom_page(
        custom_page_id: str, updates: dict[str, Any]
    ) -> str:
        """Update an Access custom page."""
        try:
            return api_put(f"access/custom_pages/{custom_page_id}", updates)
        except Exception as e:
            return f"Error updating custom page: {e}"

    @mcp.tool()
    def delete_access_custom_page(custom_page_id: str) -> str:
        """Delete an Access custom page."""
        try:
            return api_delete(f"access/custom_pages/{custom_page_id}")
        except Exception as e:
            return f"Error deleting custom page: {e}"

    # ── Bookmarks ──

    @mcp.tool()
    def list_access_bookmarks() -> str:
        """List all Access bookmark applications."""
        try:
            return api_get("access/bookmarks")
        except Exception as e:
            return f"Error listing bookmarks: {e}"

    @mcp.tool()
    def get_access_bookmark(bookmark_id: str) -> str:
        """Get a single Access bookmark."""
        try:
            return api_get(f"access/bookmarks/{bookmark_id}")
        except Exception as e:
            return f"Error getting bookmark: {e}"

    @mcp.tool()
    def create_access_bookmark(
        name: str, domain: str, logo_url: str | None = None, app_launcher_visible: bool = True
    ) -> str:
        """Create an Access bookmark application."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "domain": domain,
                "app_launcher_visible": app_launcher_visible,
            }
            if logo_url:
                body["logo_url"] = logo_url
            return api_post("access/bookmarks", body)
        except Exception as e:
            return f"Error creating bookmark: {e}"

    @mcp.tool()
    def update_access_bookmark(bookmark_id: str, updates: dict[str, Any]) -> str:
        """Update an Access bookmark."""
        try:
            return api_put(f"access/bookmarks/{bookmark_id}", updates)
        except Exception as e:
            return f"Error updating bookmark: {e}"

    @mcp.tool()
    def delete_access_bookmark(bookmark_id: str) -> str:
        """Delete an Access bookmark."""
        try:
            return api_delete(f"access/bookmarks/{bookmark_id}")
        except Exception as e:
            return f"Error deleting bookmark: {e}"

    # ── Identity Providers ──

    @mcp.tool()
    def list_access_identity_providers() -> str:
        """List all Access identity providers."""
        try:
            return api_get("access/identity_providers")
        except Exception as e:
            return f"Error listing identity providers: {e}"

    @mcp.tool()
    def get_access_identity_provider(identity_provider_id: str) -> str:
        """Get a single Access identity provider."""
        try:
            return api_get(f"access/identity_providers/{identity_provider_id}")
        except Exception as e:
            return f"Error getting identity provider: {e}"

    @mcp.tool()
    def create_access_identity_provider(
        name: str, type: str, config: dict[str, Any]
    ) -> str:
        """Create an Access identity provider. Types: onetimepin, azureAD, saml, centrify, facebook, github, google-apps, google, okta, onelogin, pingone, yandex."""
        try:
            return api_post(
                "access/identity_providers",
                {"name": name, "type": type, "config": config},
            )
        except Exception as e:
            return f"Error creating identity provider: {e}"

    @mcp.tool()
    def update_access_identity_provider(
        identity_provider_id: str, updates: dict[str, Any]
    ) -> str:
        """Update an Access identity provider."""
        try:
            return api_put(
                f"access/identity_providers/{identity_provider_id}", updates
            )
        except Exception as e:
            return f"Error updating identity provider: {e}"

    # ── Logs ──

    @mcp.tool()
    def get_access_authentication_logs(since: str | None = None, until: str | None = None) -> str:
        """Get Access authentication audit logs. Dates in ISO 8601 format."""
        try:
            params: dict[str, Any] = {}
            if since:
                params["since"] = since
            if until:
                params["until"] = until
            return api_get("access/logs/access_requests", params or None)
        except Exception as e:
            return f"Error getting authentication logs: {e}"

    @mcp.tool()
    def get_access_scim_update_logs(
        idp_id: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """Get Access SCIM update logs."""
        try:
            params: dict[str, Any] = {}
            if idp_id:
                params["idp_id"] = idp_id
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("access/logs/scim/updates", params or None)
        except Exception as e:
            return f"Error getting SCIM update logs: {e}"

    # ── Keys ──

    @mcp.tool()
    def get_access_key_configuration() -> str:
        """Get the Access key rotation settings."""
        try:
            return api_get("access/keys")
        except Exception as e:
            return f"Error getting key configuration: {e}"

    @mcp.tool()
    def update_access_key_configuration(key_rotation_interval_days: int) -> str:
        """Update Access key rotation interval (in days)."""
        try:
            return api_put(
                "access/keys",
                {"key_rotation_interval_days": key_rotation_interval_days},
            )
        except Exception as e:
            return f"Error updating key configuration: {e}"

    @mcp.tool()
    def rotate_access_keys() -> str:
        """Rotate Access signing keys."""
        try:
            return api_post("access/keys/rotate")
        except Exception as e:
            return f"Error rotating access keys: {e}"

    # ── Organizations ──

    @mcp.tool()
    def get_access_organization() -> str:
        """Get the Zero Trust organization configuration."""
        try:
            return api_get("access/organizations")
        except Exception as e:
            return f"Error getting organization: {e}"

    @mcp.tool()
    def create_access_organization(
        name: str,
        auth_domain: str,
        is_ui_read_only: bool = False,
        user_seat_expiration_inactive_time: str | None = None,
        auto_redirect_to_identity: bool = False,
    ) -> str:
        """Create a Zero Trust organization."""
        try:
            body: dict[str, Any] = {
                "name": name,
                "auth_domain": auth_domain,
                "is_ui_read_only": is_ui_read_only,
                "auto_redirect_to_identity": auto_redirect_to_identity,
            }
            if user_seat_expiration_inactive_time:
                body["user_seat_expiration_inactive_time"] = (
                    user_seat_expiration_inactive_time
                )
            return api_post("access/organizations", body)
        except Exception as e:
            return f"Error creating organization: {e}"

    @mcp.tool()
    def update_access_organization(updates: dict[str, Any]) -> str:
        """Update the Zero Trust organization configuration."""
        try:
            return api_put("access/organizations", updates)
        except Exception as e:
            return f"Error updating organization: {e}"

    @mcp.tool()
    def revoke_access_user_tokens(email: str) -> str:
        """Revoke all tokens for a user by email."""
        try:
            return api_post("access/organizations/revoke_user", {"email": email})
        except Exception as e:
            return f"Error revoking user tokens: {e}"

    # ── Users ──

    @mcp.tool()
    def list_access_users(
        name: str | None = None,
        email: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all Access users."""
        try:
            params: dict[str, Any] = {}
            if name:
                params["name"] = name
            if email:
                params["email"] = email
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("access/users", params or None)
        except Exception as e:
            return f"Error listing access users: {e}"

    @mcp.tool()
    def get_access_user(user_id: str) -> str:
        """Get a single Access user."""
        try:
            return api_get(f"access/users/{user_id}")
        except Exception as e:
            return f"Error getting access user: {e}"

    @mcp.tool()
    def get_access_user_active_sessions(user_id: str) -> str:
        """Get active sessions for an Access user."""
        try:
            return api_get(f"access/users/{user_id}/active_sessions")
        except Exception as e:
            return f"Error getting user active sessions: {e}"

    @mcp.tool()
    def get_access_user_last_seen_identity(user_id: str) -> str:
        """Get last seen identity for an Access user."""
        try:
            return api_get(f"access/users/{user_id}/last_seen_identity")
        except Exception as e:
            return f"Error getting user last seen identity: {e}"

    @mcp.tool()
    def get_access_user_failed_logins(user_id: str) -> str:
        """Get failed login attempts for an Access user."""
        try:
            return api_get(f"access/users/{user_id}/failed_logins")
        except Exception as e:
            return f"Error getting user failed logins: {e}"

    # ── Infrastructure Targets ──

    @mcp.tool()
    def list_infrastructure_targets(
        hostname: str | None = None,
        page: int | None = None,
        per_page: int | None = None,
    ) -> str:
        """List all infrastructure targets."""
        try:
            params: dict[str, Any] = {}
            if hostname:
                params["hostname"] = hostname
            if page:
                params["page"] = page
            if per_page:
                params["per_page"] = per_page
            return api_get("infrastructure/targets", params or None)
        except Exception as e:
            return f"Error listing infrastructure targets: {e}"

    @mcp.tool()
    def get_infrastructure_target(target_id: str) -> str:
        """Get a single infrastructure target."""
        try:
            return api_get(f"infrastructure/targets/{target_id}")
        except Exception as e:
            return f"Error getting infrastructure target: {e}"

    @mcp.tool()
    def create_infrastructure_target(
        hostname: str, ip: dict[str, Any]
    ) -> str:
        """Create an infrastructure target. IP should include ipv4/ipv6 addresses and virtual_network_id."""
        try:
            return api_post(
                "infrastructure/targets", {"hostname": hostname, "ip": ip}
            )
        except Exception as e:
            return f"Error creating infrastructure target: {e}"

    @mcp.tool()
    def update_infrastructure_target(
        target_id: str, updates: dict[str, Any]
    ) -> str:
        """Update an infrastructure target."""
        try:
            return api_put(f"infrastructure/targets/{target_id}", updates)
        except Exception as e:
            return f"Error updating infrastructure target: {e}"

    @mcp.tool()
    def delete_infrastructure_target(target_id: str) -> str:
        """Delete an infrastructure target."""
        try:
            return api_delete(f"infrastructure/targets/{target_id}")
        except Exception as e:
            return f"Error deleting infrastructure target: {e}"

    # ── Seats ──

    @mcp.tool()
    def update_access_seats(seats: list[dict[str, Any]]) -> str:
        """Update user seat assignments. Each seat: {access_seat: bool, gateway_seat: bool, seat_uid: str}."""
        try:
            return api_patch("access/seats", seats)
        except Exception as e:
            return f"Error updating seats: {e}"

    # ── Gateway CA ──

    @mcp.tool()
    def list_access_gateway_ca() -> str:
        """List short-lived certificate CAs."""
        try:
            return api_get("access/gateway_ca")
        except Exception as e:
            return f"Error listing gateway CAs: {e}"

    @mcp.tool()
    def create_access_gateway_ca() -> str:
        """Create a new short-lived certificate CA."""
        try:
            return api_post("access/gateway_ca")
        except Exception as e:
            return f"Error creating gateway CA: {e}"

    @mcp.tool()
    def delete_access_gateway_ca(certificate_id: str) -> str:
        """Delete a short-lived certificate CA."""
        try:
            return api_delete(f"access/gateway_ca/{certificate_id}")
        except Exception as e:
            return f"Error deleting gateway CA: {e}"
