package com.labshare;

import org.junit.jupiter.api.Test;
import org.testcontainers.containers.GenericContainer;
import org.testcontainers.containers.MySQLContainer;
import org.testcontainers.containers.PostgreSQLContainer;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;

import java.sql.DriverManager;

import static org.assertj.core.api.Assertions.assertThat;

@Testcontainers(disabledWithoutDocker = true)
class InfrastructureContainerTest {
    @Container
    static MySQLContainer<?> mysql = new MySQLContainer<>("mysql:8.4");

    @Container
    static PostgreSQLContainer<?> pgvector = new PostgreSQLContainer<>("pgvector/pgvector:pg16");

    @Container
    static GenericContainer<?> redis = new GenericContainer<>("redis:7.4-alpine").withExposedPorts(6379);

    @Container
    static GenericContainer<?> rabbit = new GenericContainer<>("rabbitmq:4-management").withExposedPorts(5672);

    @Test
    void infrastructureStartsAndAcceptsRealOperations() throws Exception {
        assertThat(mysql.isRunning()).isTrue();
        assertThat(pgvector.isRunning()).isTrue();
        assertThat(redis.isRunning()).isTrue();
        assertThat(rabbit.isRunning()).isTrue();

        try (var connection = DriverManager.getConnection(mysql.getJdbcUrl(), mysql.getUsername(), mysql.getPassword());
             var statement = connection.createStatement();
             var result = statement.executeQuery("SELECT 1")) {
            assertThat(result.next()).isTrue();
            assertThat(result.getInt(1)).isEqualTo(1);
        }

        try (var connection = DriverManager.getConnection(pgvector.getJdbcUrl(), pgvector.getUsername(), pgvector.getPassword());
             var statement = connection.createStatement()) {
            statement.execute("CREATE EXTENSION IF NOT EXISTS vector");
            try (var result = statement.executeQuery("SELECT '[1,2,3]'::vector <-> '[1,2,4]'::vector")) {
                assertThat(result.next()).isTrue();
                assertThat(result.getDouble(1)).isEqualTo(1.0);
            }
        }

        var redisPing = redis.execInContainer("redis-cli", "ping");
        assertThat(redisPing.getExitCode()).isZero();
        assertThat(redisPing.getStdout()).contains("PONG");

        var rabbitPing = rabbit.execInContainer("rabbitmq-diagnostics", "-q", "ping");
        assertThat(rabbitPing.getExitCode()).isZero();
        assertThat(rabbitPing.getStdout()).containsIgnoringCase("ping succeeded");
    }
}
