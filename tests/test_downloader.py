import io
import os
import tempfile
import unittest
from unittest import mock

from PIL import Image
from PyPDF2 import PdfReader

import fliphtml5_downloader as downloader


class DownloaderTests(unittest.TestCase):
    def test_book_id_rejects_path_and_url_injection(self):
        self.assertTrue(downloader.valid_book_id("taiws/2026-National-Magazine-LR"))
        for value in ("../secret/book", "https://example.com/book", "one/two/three"):
            with self.subTest(value=value):
                self.assertFalse(downloader.valid_book_id(value))

    def test_presets_and_overrides(self):
        args = downloader.parse_args(["--preset", "compact", "--jpeg-quality", "55"])
        self.assertEqual(args.max_workers, 4)
        self.assertEqual(args.jpeg_quality, 55)
        self.assertEqual(downloader.parse_args(["--preset", "fast"]).max_workers, 15)

    def test_invalid_page_id_never_requests_or_writes_outside_folder(self):
        session = mock.Mock()
        with tempfile.TemporaryDirectory() as folder:
            result = downloader.download_image(
                (session, "../outside", "book/id", folder, False, 85)
            )
            self.assertEqual(result, ("failed", None))
            session.get.assert_not_called()
            self.assertEqual(os.listdir(folder), [])

    def test_download_converts_image_using_requested_jpeg_quality(self):
        image_bytes = io.BytesIO()
        Image.new("RGB", (4, 4), "red").save(image_bytes, format="PNG")
        image_bytes.seek(0)
        response = mock.Mock(
            status_code=200,
            raw=image_bytes,
            url="https://online.fliphtml5.com/book/id/image.webp",
        )
        session = mock.Mock()
        session.get.return_value = response

        with tempfile.TemporaryDirectory() as folder:
            original_save = Image.Image.save
            with mock.patch.object(
                Image.Image, "save", autospec=True, side_effect=original_save
            ) as save:
                result = downloader.download_image(
                    (session, "page_1", "book/id", folder, False, 55)
                )
            self.assertEqual(result, ("downloaded", None))
            self.assertEqual(save.call_args.kwargs["quality"], 55)
            with Image.open(os.path.join(folder, "page_1.jpg")) as saved:
                self.assertEqual(saved.format, "JPEG")

    def test_external_redirect_is_rejected(self):
        response = mock.Mock(
            status_code=200,
            url="https://fliphtml5.com/",
        )
        session = mock.Mock()
        session.get.return_value = response

        with tempfile.TemporaryDirectory() as folder:
            result = downloader.download_image(
                (session, "page_1", "book/id", folder, False, 85)
            )
            self.assertEqual(result[0], "failed")
            self.assertEqual(os.listdir(folder), [])
            self.assertEqual(session.get.call_count, 6)
            self.assertEqual(response.close.call_count, 6)

    def test_pdf_generation_skips_corrupt_images_and_cleans_temps(self):
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, "bad.jpg"), "wb") as corrupted:
                corrupted.write(b"not an image")
            Image.new("RGB", (4, 4), "blue").save(
                os.path.join(folder, "good.jpg"), format="JPEG"
            )
            Image.new("RGB", (4, 4), "green").save(
                os.path.join(folder, "good2.jpg"), format="JPEG"
            )
            output_pdf = os.path.join(folder, "book.pdf")

            with mock.patch.object(downloader, "_pdf_chunk_size", return_value=1):
                downloader.convert_images_to_pdf(
                    folder, output_pdf, ["../bad", "bad", "good", "good2"],
                    downloader.LANGUAGES["en"]
                )

            self.assertEqual(len(PdfReader(output_pdf).pages), 2)
            self.assertEqual(
                sorted(os.listdir(folder)),
                ["bad.jpg", "book.pdf", "good.jpg", "good2.jpg"],
            )

    def test_pdf_chunk_size_is_bounded_by_available_memory(self):
        with mock.patch.object(
            downloader.os, "sysconf", side_effect=[2, 4096]
        ):
            self.assertEqual(downloader._pdf_chunk_size(), 1)
        with mock.patch.object(
            downloader.os, "sysconf", side_effect=[10**9, 4096]
        ):
            self.assertEqual(downloader._pdf_chunk_size(), 50)


if __name__ == "__main__":
    unittest.main()
