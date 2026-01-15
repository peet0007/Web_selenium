
Feature: MCP Auto coverage for LoginPage

  Scenario: MCP path LoginPage -> DashboardPage
    Given MCP user is on LoginPage
    When MCP login(valid)
    Then MCP user should be on DashboardPage
