"""Gateway logging tools - DNS, HTTP, and network activity logs via GraphQL analytics."""

from typing import Any

from mcp.server.fastmcp import FastMCP

from cloudflare_zt_mcp_server.api_client import _get_config, graphql_query


def _build_filter(
    since: str,
    until: str,
    **kwargs: Any,
) -> dict[str, Any]:
    f: dict[str, Any] = {
        "datetime_gt": since,
        "datetime_lt": until,
    }
    for key, val in kwargs.items():
        if val is not None:
            f[key] = val
    return f


def register_logging_tools(mcp: FastMCP) -> None:

    @mcp.tool()
    def query_gateway_dns_logs(
        since: str,
        until: str,
        limit: int = 50,
        query_name: str | None = None,
        query_name_like: str | None = None,
        resolver_decision: int | None = None,
        policy_name: str | None = None,
        location_name: str | None = None,
    ) -> str:
        """Query Gateway DNS activity logs. Times are ISO-8601 UTC (e.g. '2026-04-17T00:00:00Z'). resolver_decision values (per Cloudflare Gateway logs docs): 3=blockedByCategory, 4=allowedOnNoLocation, 5=allowedOnNoPolicyMatch, 6=blockedAlwaysCategory, 7=overrideForSafeSearch, 8=overrideApplied, 9=blockedRule (matched a Block policy), 10=allowedRule (matched an Allow policy). Use policy_name to see which policy applied."""
        try:
            _, account_id = _get_config()
            filt = _build_filter(
                since,
                until,
                queryName=query_name,
                queryName_like=query_name_like,
                resolverDecision=resolver_decision,
                policyName=policy_name,
                locationName=location_name,
            )
            query = """
            query($accountTag: String!, $filter: AccountGatewayResolverQueriesAdaptiveGroupsFilter_InputObject!, $limit: Int!) {
              viewer {
                accounts(filter: {accountTag: $accountTag}) {
                  gatewayResolverQueriesAdaptiveGroups(limit: $limit, filter: $filter, orderBy: [datetime_DESC]) {
                    count
                    dimensions {
                      datetime
                      queryName
                      resolverDecision
                      resolvedIps
                      policyName
                      locationName
                      categoryNames
                      matchedApplicationName
                      srcIpCountry
                    }
                  }
                }
              }
            }
            """
            return graphql_query(query, {
                "accountTag": account_id,
                "filter": filt,
                "limit": limit,
            })
        except Exception as e:
            return f"Error querying DNS logs: {e}"

    @mcp.tool()
    def query_gateway_network_logs(
        since: str,
        until: str,
        limit: int = 50,
        action: str | None = None,
        email: str | None = None,
        device_id: str | None = None,
        source_ip: str | None = None,
        destination_ip: str | None = None,
        destination_port: int | None = None,
        sni: str | None = None,
        sni_like: str | None = None,
    ) -> str:
        """Query Gateway network (L4) session logs. Times are ISO-8601 UTC."""
        try:
            _, account_id = _get_config()
            filt = _build_filter(
                since,
                until,
                action=action,
                email=email,
                deviceId=device_id,
                sourceIp=source_ip,
                destinationIp=destination_ip,
                destinationPort=destination_port,
                sni=sni,
                sni_like=sni_like,
            )
            query = """
            query($accountTag: String!, $filter: AccountGatewayL4SessionsAdaptiveGroupsFilter_InputObject!, $limit: Int!) {
              viewer {
                accounts(filter: {accountTag: $accountTag}) {
                  gatewayL4SessionsAdaptiveGroups(limit: $limit, filter: $filter, orderBy: [datetime_DESC]) {
                    count
                    dimensions {
                      datetime
                      action
                      email
                      deviceId
                      sourceIp
                      sourceInternalIp
                      destinationIp
                      destinationPort
                      transport
                      detectedProtocol
                      sni
                      applicationNames
                      categoryNames
                    }
                  }
                }
              }
            }
            """
            return graphql_query(query, {
                "accountTag": account_id,
                "filter": filt,
                "limit": limit,
            })
        except Exception as e:
            return f"Error querying network logs: {e}"

    @mcp.tool()
    def query_gateway_http_logs(
        since: str,
        until: str,
        limit: int = 50,
        action: str | None = None,
        email: str | None = None,
        device_id: str | None = None,
        url: str | None = None,
        url_like: str | None = None,
        http_host: str | None = None,
        http_host_like: str | None = None,
        http_status_code: int | None = None,
    ) -> str:
        """Query Gateway HTTP (L7) request logs. Times are ISO-8601 UTC."""
        try:
            _, account_id = _get_config()
            filt = _build_filter(
                since,
                until,
                action=action,
                email=email,
                deviceId=device_id,
                url=url,
                url_like=url_like,
                httpHost=http_host,
                httpHost_like=http_host_like,
                httpStatusCode=http_status_code,
            )
            query = """
            query($accountTag: String!, $filter: AccountGatewayL7RequestsAdaptiveGroupsFilter_InputObject!, $limit: Int!) {
              viewer {
                accounts(filter: {accountTag: $accountTag}) {
                  gatewayL7RequestsAdaptiveGroups(limit: $limit, filter: $filter, orderBy: [datetime_DESC]) {
                    count
                    dimensions {
                      datetime
                      action
                      email
                      deviceId
                      url
                      httpHost
                      httpStatusCode
                      isIsolated
                      applicationNames
                      categoryNames
                      sourceInternalIp
                    }
                  }
                }
              }
            }
            """
            return graphql_query(query, {
                "accountTag": account_id,
                "filter": filt,
                "limit": limit,
            })
        except Exception as e:
            return f"Error querying HTTP logs: {e}"
