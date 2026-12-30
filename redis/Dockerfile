FROM redis:7-alpine

EXPOSE 6379

# Save every write to disk so data can survive restarts
CMD ["redis-server", "--appendonly", "yes"]
