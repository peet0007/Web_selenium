class FeatureGenerator:
    @staticmethod
    def generate(src, action, dest):
        return f"""
Feature: MCP Auto coverage for {src}

  Scenario: MCP path {src} -> {dest}
    Given MCP user is on {src}
    When MCP {action}
    Then MCP user should be on {dest}
"""