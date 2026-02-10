/** @type {import('jest').Config} */
const config = {
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['jest-fetch-mock/setupJest.js'],
};

module.exports = config;