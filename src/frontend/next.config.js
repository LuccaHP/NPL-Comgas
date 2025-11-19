/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    urlImports: ['https://esm.sh/']
  },
  output: 'standalone',
}

module.exports = nextConfig 