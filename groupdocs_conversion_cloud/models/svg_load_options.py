# coding: utf-8

# -----------------------------------------------------------------------------------
# <copyright company="Aspose Pty Ltd" file="SvgLoadOptions.py">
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

from groupdocs_conversion_cloud.models import LoadOptions

class SvgLoadOptions(LoadOptions):
    """
    Options for loading SVG and SVGZ documents
    """

    """
    Attributes:
      swagger_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    swagger_types = {
        'minimum_width': 'int',
        'minimum_height': 'int',
        'crop_to_content_bounds': 'bool',
        'skip_external_resources': 'bool'
    }

    attribute_map = {
        'minimum_width': 'MinimumWidth',
        'minimum_height': 'MinimumHeight',
        'crop_to_content_bounds': 'CropToContentBounds',
        'skip_external_resources': 'SkipExternalResources'
    }

    def __init__(self, minimum_width=None, minimum_height=None, crop_to_content_bounds=None, skip_external_resources=None, **kwargs):  # noqa: E501
        """Initializes new instance of SvgLoadOptions"""  # noqa: E501

        self._minimum_width = None
        self._minimum_height = None
        self._crop_to_content_bounds = None
        self._skip_external_resources = None

        if minimum_width is not None:
            self.minimum_width = minimum_width
        if minimum_height is not None:
            self.minimum_height = minimum_height
        if crop_to_content_bounds is not None:
            self.crop_to_content_bounds = crop_to_content_bounds
        if skip_external_resources is not None:
            self.skip_external_resources = skip_external_resources

        base = super(SvgLoadOptions, self)
        base.__init__(**kwargs)

        self.swagger_types.update(base.swagger_types)
        self.attribute_map.update(base.attribute_map)
    
    @property
    def minimum_width(self):
        """
        Gets the minimum_width.  # noqa: E501

        Minimum width of the rendered image when converting to raster formats. Default: 800  # noqa: E501

        :return: The minimum_width.  # noqa: E501
        :rtype: int
        """
        return self._minimum_width

    @minimum_width.setter
    def minimum_width(self, minimum_width):
        """
        Sets the minimum_width.

        Minimum width of the rendered image when converting to raster formats. Default: 800  # noqa: E501

        :param minimum_width: The minimum_width.  # noqa: E501
        :type: int
        """
        if minimum_width is None:
            raise ValueError("Invalid value for `minimum_width`, must not be `None`")  # noqa: E501
        self._minimum_width = minimum_width
    
    @property
    def minimum_height(self):
        """
        Gets the minimum_height.  # noqa: E501

        Minimum height of the rendered image when converting to raster formats. Default: 600  # noqa: E501

        :return: The minimum_height.  # noqa: E501
        :rtype: int
        """
        return self._minimum_height

    @minimum_height.setter
    def minimum_height(self, minimum_height):
        """
        Sets the minimum_height.

        Minimum height of the rendered image when converting to raster formats. Default: 600  # noqa: E501

        :param minimum_height: The minimum_height.  # noqa: E501
        :type: int
        """
        if minimum_height is None:
            raise ValueError("Invalid value for `minimum_height`, must not be `None`")  # noqa: E501
        self._minimum_height = minimum_height
    
    @property
    def crop_to_content_bounds(self):
        """
        Gets the crop_to_content_bounds.  # noqa: E501

        Crop the SVG bounding box to the content bounds before conversion. Default: false  # noqa: E501

        :return: The crop_to_content_bounds.  # noqa: E501
        :rtype: bool
        """
        return self._crop_to_content_bounds

    @crop_to_content_bounds.setter
    def crop_to_content_bounds(self, crop_to_content_bounds):
        """
        Sets the crop_to_content_bounds.

        Crop the SVG bounding box to the content bounds before conversion. Default: false  # noqa: E501

        :param crop_to_content_bounds: The crop_to_content_bounds.  # noqa: E501
        :type: bool
        """
        if crop_to_content_bounds is None:
            raise ValueError("Invalid value for `crop_to_content_bounds`, must not be `None`")  # noqa: E501
        self._crop_to_content_bounds = crop_to_content_bounds
    
    @property
    def skip_external_resources(self):
        """
        Gets the skip_external_resources.  # noqa: E501

        If true, external resources referenced by the document are not loaded. Local files are never loaded, and remote resources only from public addresses. Default: true  # noqa: E501

        :return: The skip_external_resources.  # noqa: E501
        :rtype: bool
        """
        return self._skip_external_resources

    @skip_external_resources.setter
    def skip_external_resources(self, skip_external_resources):
        """
        Sets the skip_external_resources.

        If true, external resources referenced by the document are not loaded. Local files are never loaded, and remote resources only from public addresses. Default: true  # noqa: E501

        :param skip_external_resources: The skip_external_resources.  # noqa: E501
        :type: bool
        """
        if skip_external_resources is None:
            raise ValueError("Invalid value for `skip_external_resources`, must not be `None`")  # noqa: E501
        self._skip_external_resources = skip_external_resources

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
        if not isinstance(other, SvgLoadOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
