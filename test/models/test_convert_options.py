# coding: utf-8

# -----------------------------------------------------------------------------------
# <copyright company="Aspose Pty Ltd" file="test_convert_options.py">
#   Copyright (c) Aspose Pty Ltd
# </copyright>
# <summary>
#   Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
#
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.
#
#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.
# </summary>
# -----------------------------------------------------------------------------------

from __future__ import absolute_import

import unittest

from groupdocs_conversion_cloud import (ConvertOptions, ConvertSettings, DocLangConvertOptions,
                                        MarkdownConvertOptions, WebConvertOptions, WordProcessingConvertOptions)
from groupdocs_conversion_cloud.api_client import ApiClient
from groupdocs_conversion_cloud.configuration import Configuration


class TestConvertOptions(unittest.TestCase):
    """Convert options models unit tests (do not require a cloud connection)"""

    def setUp(self):
        self.client = ApiClient(Configuration("sid", "key"))

    def serialize(self, obj):
        return self.client.sanitize_for_serialization(obj)

    def deserialize(self, data, klass):
        # the service responds with camelCase property names
        return self.client._ApiClient__deserialize(data, klass)

    def test_doc_lang_convert_options(self):
        options = DocLangConvertOptions(include_locations=False, include_page_images=True, from_page=1, pages_count=2)
        self.assertIsInstance(options, ConvertOptions)
        data = self.serialize(options)
        self.assertEqual(False, data["IncludeLocations"])
        self.assertEqual(True, data["IncludePageImages"])
        self.assertEqual(1, data["FromPage"])
        self.assertEqual(2, data["PagesCount"])

    def test_markdown_convert_options(self):
        options = WordProcessingConvertOptions(markdown_options=MarkdownConvertOptions(export_images_as_base64=False))
        data = self.serialize(ConvertSettings(file_path="WordProcessing/one-page.docx", format="md",
                                              convert_options=options))
        self.assertEqual({"ExportImagesAsBase64": False}, data["ConvertOptions"]["MarkdownOptions"])
        with self.assertRaises(ValueError):
            MarkdownConvertOptions().export_images_as_base64 = None

    def test_markdown_convert_options_deserialization(self):
        options = self.deserialize({"markdownOptions": {"exportImagesAsBase64": False}, "pdfRecognitionMode": "Flow"},
                                   "WordProcessingConvertOptions")
        self.assertIsInstance(options.markdown_options, MarkdownConvertOptions)
        self.assertFalse(options.markdown_options.export_images_as_base64)
        self.assertEqual("Flow", options.pdf_recognition_mode)

    def test_web_slide_show(self):
        options = WebConvertOptions(slide_show=True)
        self.assertEqual(True, self.serialize(options)["SlideShow"])
        self.assertTrue(self.deserialize({"slideShow": True}, "WebConvertOptions").slide_show)


if __name__ == '__main__':
    unittest.main()
