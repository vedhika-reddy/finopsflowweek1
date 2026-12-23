import unittest
from src.provider_detector import detect_provider


class TestProviderDetection(unittest.TestCase):

    def test_aws_detection(self):
        columns = [
            "lineItem/UnblendedCost",
            "bill/PayerAccountId",
            "lineItem/LineItemType"
        ]
        self.assertEqual(
            detect_provider(columns).lower(), "aws"
        )

    def test_azure_detection(self):
        columns = [
            "CostInBillingCurrency",
            "MeterCategory",
            "ChargeType"
        ]
        self.assertEqual(
            detect_provider(columns).lower(), "azure"
        )

    def test_focus_detection(self):
        columns = [
            "ProviderName",
            "EffectiveCost",
            "ChargePeriodStart"
        ]
        self.assertEqual(
            detect_provider(columns).lower(), "focus"
        )


if __name__ == "__main__":
    unittest.main()