"""Application-service tests that do not require a running database."""

import unittest
import asyncio
import os
from datetime import datetime, timezone
from unittest.mock import patch

from app import report_service


class ReportServiceTests(unittest.TestCase):
    def test_search_returns_serializable_limited_results(self):
        report = {
            "id": 3,
            "item_name": "Keys",
            "description": "Silver keys",
            "category": "Keys",
            "location": "Library",
            "report_type": "Lost",
            "created_at": datetime(2026, 1, 1, tzinfo=timezone.utc),
        }
        with patch.object(report_service, "search_reports", return_value=[report, report]):
            result = report_service.find_reports(item_name="Keys", limit=1)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["created_at"], "2026-01-01T00:00:00+00:00")

    def test_invalid_search_is_rejected(self):
        with self.assertRaises(ValueError):
            report_service.find_reports(report_type="Unknown")
        with self.assertRaises(ValueError):
            report_service.find_reports(limit=0)

    def test_create_uses_application_validation(self):
        with patch.object(report_service, "insert_report", return_value=7) as insert:
            result = report_service.create_report(" Keys ", "Silver", "Keys", "Library", "Lost")
            self.assertEqual(result["id"], 7)
            insert.assert_called_once_with("Keys", "Silver", "Keys", "Library", "Lost")
        with patch.object(report_service, "insert_report") as insert:
            with self.assertRaises(ValueError):
                report_service.create_report("", "Silver", "Keys", "Library", "Lost")
            insert.assert_not_called()


class CampusTokenVerifierTests(unittest.TestCase):
    def test_read_and_write_tokens_have_separate_scopes(self):
        with patch.dict(os.environ, {
            "MCP_API_TOKENS": (
                '{"read-secret":{"subject":"reader","scopes":["campus:read"]},'
                '"write-secret":{"subject":"writer","scopes":["campus:read","campus:write"]}}'
            ),
        }, clear=False):
            from app.mcp_server import CampusTokenVerifier
            verifier = CampusTokenVerifier()

            async def verify():
                read = await verifier.verify_token("read-secret")
                write = await verifier.verify_token("write-secret")
                rejected = await verifier.verify_token("wrong-secret")
                return read, write, rejected

            read, write, rejected = asyncio.run(verify())

        self.assertEqual(read.subject, "reader")
        self.assertEqual(read.scopes, ["campus:read"])
        self.assertIn("campus:write", write.scopes)
        self.assertIsNone(rejected)


if __name__ == "__main__":
    unittest.main()
