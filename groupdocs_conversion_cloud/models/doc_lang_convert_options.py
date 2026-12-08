# coding: utf-8

# -----------------------------------------------------------------------------------
# <copyright company="Aspose Pty Ltd" file="DocLangConvertOptions.py">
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

from groupdocs_conversion_cloud.models import ConvertOptions

class DocLangConvertOptions(ConvertOptions):
    """
    Options for conversion to DocLang: bare DocLang markup (dclg) or a DocLang archive with pictures (dclx). DocLang describes the document structure and text for LLM and RAG pipelines. Watermarks are not supported.
    """

    """
    Attributes:
      swagger_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    swagger_types = {
        'include_locations': 'bool',
        'include_page_images': 'bool'
    }

    attribute_map = {
        'include_locations': 'IncludeLocations',
        'include_page_images': 'IncludePageImages'
    }

    def __init__(self, include_locations=None, include_page_images=None, **kwargs):  # noqa: E501
        """Initializes new instance of DocLangConvertOptions"""  # noqa: E501

        self._include_locations = None
        self._include_page_images = None

        if include_locations is not None:
            self.include_locations = include_locations
        if include_page_images is not None:
            self.include_page_images = include_page_images

        base = super(DocLangConvertOptions, self)
        base.__init__(**kwargs)

        self.swagger_types.update(base.swagger_types)
        self.attribute_map.update(base.attribute_map)
    
    @property
    def include_locations(self):
        """
        Gets the include_locations.  # noqa: E501

        Write where each element is on its page. Default: true  # noqa: E501

        :return: The include_locations.  # noqa: E501
        :rtype: bool
        """
        return self._include_locations

    @include_locations.setter
    def include_locations(self, include_locations):
        """
        Sets the include_locations.

        Write where each element is on its page. Default: true  # noqa: E501

        :param include_locations: The include_locations.  # noqa: E501
        :type: bool
        """
        if include_locations is None:
            raise ValueError("Invalid value for `include_locations`, must not be `None`")  # noqa: E501
        self._include_locations = include_locations
    
    @property
    def include_page_images(self):
        """
        Gets the include_page_images.  # noqa: E501

        Add a picture of every page to the archive. Only for dclx: requesting page pictures with dclg fails the request. Default: false  # noqa: E501

        :return: The include_page_images.  # noqa: E501
        :rtype: bool
        """
        return self._include_page_images

    @include_page_images.setter
    def include_page_images(self, include_page_images):
        """
        Sets the include_page_images.

        Add a picture of every page to the archive. Only for dclx: requesting page pictures with dclg fails the request. Default: false  # noqa: E501

        :param include_page_images: The include_page_images.  # noqa: E501
        :type: bool
        """
        if include_page_images is None:
            raise ValueError("Invalid value for `include_page_images`, must not be `None`")  # noqa: E501
        self._include_page_images = include_page_images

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
        if not isinstance(other, DocLangConvertOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
