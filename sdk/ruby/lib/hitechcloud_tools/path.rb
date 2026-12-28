# frozen_string_literal: true

require 'uri'

module HiTechCloudTools
  PATH_PARAM = Regexp.new('/\\{([^}?]+)(\\??)\\}')

  # Fill {name} segments of a route template (URL-encoded); an empty optional {name?} segment is dropped.
  def self.expand_path(template, values)
    template.gsub(PATH_PARAM) do
      name = Regexp.last_match(1)
      optional = Regexp.last_match(2) == '?'
      value = values[name]
      if value.nil? || value.to_s.empty?
        raise ArgumentError, "missing path parameter '#{name}' for #{template}" unless optional

        ''
      else
        "/#{URI.encode_www_form_component(value.to_s).gsub('+', '%20')}"
      end
    end
  end
end
