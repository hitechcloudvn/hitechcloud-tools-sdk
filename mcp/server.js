#!/usr/bin/env node
/**
 * HiTechCloud Tools MCP Server
 */
const { Server } = require('@modelcontextprotocol/sdk/server/index.js');
const { StdioServerTransport } = require('@modelcontextprotocol/sdk/server/stdio.js');

const API_BASE = process.env.HITECHCLOUD_TOOLS_BASE_URL || 'https://api-tools.hitechcloud.vn';
const API_KEY = process.env.HITECHCLOUD_TOOLS_API_KEY;

async function apiCall(method, path, body = null) {
    const url = `${API_BASE}${path}`;
    const headers = {
        'X-API-Key': API_KEY,
        'Content-Type': 'application/json',
        'User-Agent': 'HiTechCloud-Tools-MCP/1.0'
    };
    const opts = { method, headers };
    if (body) opts.body = JSON.stringify(body);
    const res = await fetch(url, opts);
    return res.json();
}

const TOOLS = [
    {
        name: 'geoip_lookup',
        description: 'Look up geolocation for an IP address',
        inputSchema: {
            type: 'object',
            properties: { ip: { type: 'string', description: 'IP address' } },
            required: ['ip']
        }
    },
    {
        name: 'domain_whois',
        description: 'WHOIS lookup for a domain',
        inputSchema: {
            type: 'object',
            properties: { domain: { type: 'string', description: 'Domain name' } },
            required: ['domain']
        }
    },
    {
        name: 'ssl_check',
        description: 'Check SSL certificate for a domain',
        inputSchema: {
            type: 'object',
            properties: { domain: { type: 'string', description: 'Domain name' } },
            required: ['domain']
        }
    },
    {
        name: 'exchange_rates',
        description: 'Bank exchange rate table (VND) for a day; latest table when date is omitted',
        inputSchema: {
            type: 'object',
            properties: { date: { type: 'string', description: 'Listing date YYYY-MM-DD (optional)' } }
        }
    },
    {
        name: 'vietnam_provinces',
        description: 'List all Vietnamese provinces',
        inputSchema: { type: 'object', properties: {} }
    },
    {
        name: 'hash_generate',
        description: 'Hash a string with md5, sha1, sha256 or sha512',
        inputSchema: {
            type: 'object',
            properties: {
                algo: { type: 'string', description: 'Hash algorithm (md5, sha1, sha256, sha512)' },
                text: { type: 'string', description: 'Input string' }
            },
            required: ['algo', 'text']
        }
    }
];

// Routes from openapi.json (live list: GET /api/v1/portal/docs).
const enc = encodeURIComponent;
const qs = (params) => {
    const q = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== undefined && v !== null && v !== '')).toString();
    return q ? `?${q}` : '';
};
const HANDLERS = {
    geoip_lookup: (args) => apiCall('GET', `/api/geoip/lookup/${enc(args.ip)}`),
    domain_whois: (args) => apiCall('GET', `/api/domain/whois/${enc(args.domain)}`),
    ssl_check: (args) => apiCall('POST', `/api/tools/ssl/check${qs({ domain: args.domain })}`, { domain: args.domain }),
    exchange_rates: (args) => apiCall('GET', `/api/fx/rates${qs({ date: args.date })}`),
    vietnam_provinces: () => apiCall('GET', '/api/vn/provinces'),
    hash_generate: (args) => apiCall('GET', `/api/tools/crypto/hash${qs({ algo: args.algo, text: args.text })}`),
};

async function main() {
    const server = new Server(
        { name: 'hitechcloud-tools', version: '2.0.0' },
        { capabilities: { tools: {} } }
    );

    server.setRequestHandler('tools/list', async () => ({ tools: TOOLS }));
    server.setRequestHandler('tools/call', async (request) => {
        const { name, arguments: args } = request.params;
        const handler = HANDLERS[name];
        if (!handler) throw new Error(`Unknown tool: ${name}`);
        const result = await handler(args || {});
        return { content: [{ type: 'text', text: JSON.stringify(result, null, 2) }] };
    });

    const transport = new StdioServerTransport();
    await server.connect(transport);
    console.error('HiTechCloud Tools MCP server running on stdio');
}

main().catch(console.error);
