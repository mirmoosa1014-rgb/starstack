import unittest

from starstack.core import measure


class MetricsValidation(unittest.TestCase):
    def test_invalid_pixels_rejected_in_either_image(self):
        for value in [True, False, float("nan"), float("inf"), -float("inf"), "12", None]:
            for target, image in [([value], [12]), ([12], [value])]:
                with self.subTest(target=target, image=image):
                    with self.assertRaisesRegex(ValueError, "finite numeric pixels"):
                        measure(target, image)

    def test_zero_reference_flux_is_undefined(self):
        for target in [[10], [9, 11]]:
            with self.subTest(target=target):
                with self.assertRaisesRegex(ValueError, "nonzero reference flux"):
                    measure(target, target)

    def test_negative_flux_preserves_signed_definition(self):
        result = measure([8, 8], [9, 9])
        self.assertEqual(result, dict(rmse=1, bias=1, flux_error_percent=-50))
