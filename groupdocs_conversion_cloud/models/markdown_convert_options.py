# coding: utf-8

# -----------------------------------------------------------------------------------
# <copyright company="Aspose Pty Ltd" file="MarkdownConvertOptions.py">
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

import pprint
import re  # noqa: F401

import six

class MarkdownConvertOptions(object):
    """
    Markdown convert options
    """

    """
    Attributes:
      swagger_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    swagger_types = {
        'export_images_as_base64': 'bool'
    }

    attribute_map = {
        'export_images_as_base64': 'ExportImagesAsBase64'
    }

    def __init__(self, export_images_as_base64=None, **kwargs):  # noqa: E501
        """Initializes new instance of MarkdownConvertOptions"""  # noqa: E501

        self._export_images_as_base64 = None

        if export_images_as_base64 is not None:
            self.export_images_as_base64 = export_images_as_base64
    
    @property
    def export_images_as_base64(self):
        """
        Gets the export_images_as_base64.  # noqa: E501

        If true, images are embedded in the Markdown as base64 data URIs. If false, each image is returned or stored as a separate file next to the Markdown file, named \"<document name>-image<N>.<type>\", for example \"report-image1.png\", and the Markdown links to it by that name. Default: true  # noqa: E501

        :return: The export_images_as_base64.  # noqa: E501
        :rtype: bool
        """
        return self._export_images_as_base64

    @export_images_as_base64.setter
    def export_images_as_base64(self, export_images_as_base64):
        """
        Sets the export_images_as_base64.

        If true, images are embedded in the Markdown as base64 data URIs. If false, each image is returned or stored as a separate file next to the Markdown file, named \"<document name>-image<N>.<type>\", for example \"report-image1.png\", and the Markdown links to it by that name. Default: true  # noqa: E501

        :param export_images_as_base64: The export_images_as_base64.  # noqa: E501
        :type: bool
        """
        if export_images_as_base64 is None:
            raise ValueError("Invalid value for `export_images_as_base64`, must not be `None`")  # noqa: E501
        self._export_images_as_base64 = export_images_as_base64

    def to_dict(self):
        """Returns the model properties as a dict"""
        result = {}

        for attr, _ in six.iteritems(self.swagger_types):
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        return pprint.pformat(self.to_dict())

    def __repr__(self):
        """For `print` and `pprint`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, MarkdownConvertOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
