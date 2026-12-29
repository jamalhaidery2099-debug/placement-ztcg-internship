
# Stage 1: Build application
FROM node:20-alpine AS builder

WORKDIR /app

COPY package.json ./
COPY app.js ./

# Stage 2: Production runtime
FROM node:20-alpine AS runtime

ENV NODE_ENV=production

WORKDIR /app

# Create dedicated non-root user
RUN addgroup -S appgroup && \
    adduser -S appuser -G appgroup

# Copy only required application files
COPY --from=builder --chown=appuser:appgroup /app/app.js ./app.js
COPY --from=builder --chown=appuser:appgroup /app/package.json ./package.json

# Drop root privileges
USER appuser

EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
  CMD node -e "require('http').get('http://127.0.0.1:3000/health', r => process.exit(r.statusCode === 200 ? 0 : 1)).on('error', () => process.exit(1))"

CMD ["node", "app.js"]
