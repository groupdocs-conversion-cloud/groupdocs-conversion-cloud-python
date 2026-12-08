# coding: utf-8

# -----------------------------------------------------------------------------------
# <copyright company="Aspose Pty Ltd" file="test_load_options.py">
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

import json
import unittest

from groupdocs_conversion_cloud import (CadLoadOptions, ConvertSettings, DocLangLoadOptions, EmailLoadOptions,
                                        FinanceLoadOptions, LoadOptions, SvgLoadOptions, ThreeDLoadOptions)
from groupdocs_conversion_cloud.api_client import ApiClient
from groupdocs_conversion_cloud.configuration import Configuration


class TestLoadOptions(unittest.TestCase):
    """Load options models unit tests (do not require a cloud connection)"""

    def setUp(self):
        self.client = ApiClient(Configuration("sid", "key"))

    def serialize(self, obj):
        return self.client.sanitize_for_serialization(obj)

    def test_doc_lang_load_options(self):
        options = DocLangLoadOptions(format="dclx")
        self.assertIsInstance(options, LoadOptions)
        self.assertEqual({"Format": "dclx"}, self.serialize(options))

    def test_svg_load_options(self):
        options = SvgLoadOptions(minimum_width=1024, minimum_height=768, crop_to_content_bounds=True,
                                 skip_external_resources=False, format="svg")
        self.assertIsInstance(options, LoadOptions)
        self.assertEqual({"MinimumWidth": 1024, "MinimumHeight": 768, "CropToContentBounds": True,
                          "SkipExternalResources": False, "Format": "svg"}, self.serialize(options))

    def test_svg_load_options_in_settings(self):
        settings = ConvertSettings(file_path="Svg/sample.svg", format="png",
                                   load_options=SvgLoadOptions(minimum_width=1200))
        data = json.loads(json.dumps(self.serialize(settings)))
        self.assertEqual({"MinimumWidth": 1200}, data["LoadOptions"])

    def test_cad_layout_scope(self):
        self.assertEqual("Model", CadLoadOptions(layout_scope="Model").layout_scope)
        # the service may return enum as a number
        self.assertEqual("Layouts", CadLoadOptions(layout_scope="2").layout_scope)
        self.assertEqual("Layouts", self.serialize(CadLoadOptions(layout_scope="Layouts"))["LayoutScope"])
        with self.assertRaises(ValueError):
            CadLoadOptions(layout_scope="Paper")

    def test_email_merge_attachments_and_page_layout(self):
        options = EmailLoadOptions(merge_attachments=True, page_layout="ScaleToPageWidth")
        data = self.serialize(options)
        self.assertEqual(True, data["MergeAttachments"])
        self.assertEqual("ScaleToPageWidth", data["PageLayout"])
        self.assertEqual("ScaleToPageHeight", EmailLoadOptions(page_layout="2").page_layout)
        with self.assertRaises(ValueError):
            EmailLoadOptions(page_layout="FitToPage")

    def test_skip_external_resources(self):
        for model in (FinanceLoadOptions, ThreeDLoadOptions):
            data = self.serialize(model(skip_external_resources=False))
            self.assertEqual(False, data["SkipExternalResources"], model.__name__)


if __name__ == '__main__':
    unittest.main()
