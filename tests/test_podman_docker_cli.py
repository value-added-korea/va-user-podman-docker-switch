#!/usr/bin/env python3
import sys
import os
import unittest
from unittest.mock import patch

# Allow relative import of src modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
import podman_docker_cli

class TestPodmanDockerCli(unittest.TestCase):

    @patch('podman_docker_cli.subprocess.run')
    def test_enable_podman(self, mock_run):
        podman_docker_cli.enable_podman()
        # Should call systemctl --user start podman.socket and podman.service
        mock_run.assert_any_call(['systemctl', '--user', 'start', 'podman.socket'], check=True, stdout=-3, stderr=-3)
        mock_run.assert_any_call(['systemctl', '--user', 'start', 'podman.service'], check=True, stdout=-3, stderr=-3)
        self.assertEqual(mock_run.call_count, 2)

    @patch('podman_docker_cli.subprocess.run')
    def test_disable_podman(self, mock_run):
        podman_docker_cli.disable_podman()
        mock_run.assert_any_call(['systemctl', '--user', 'stop', 'podman.socket'], check=True, stdout=-3, stderr=-3)
        mock_run.assert_any_call(['systemctl', '--user', 'stop', 'podman.service'], check=True, stdout=-3, stderr=-3)
        self.assertEqual(mock_run.call_count, 2)

    @patch('podman_docker_cli.subprocess.run')
    def test_enable_docker(self, mock_run):
        podman_docker_cli.enable_docker()
        mock_run.assert_any_call(['systemctl', '--user', 'start', 'docker.socket'], check=True, stdout=-3, stderr=-3)
        mock_run.assert_any_call(['systemctl', '--user', 'start', 'docker.service'], check=True, stdout=-3, stderr=-3)
        self.assertEqual(mock_run.call_count, 2)

    @patch('podman_docker_cli.subprocess.run')
    def test_disable_docker(self, mock_run):
        podman_docker_cli.disable_docker()
        mock_run.assert_any_call(['systemctl', '--user', 'stop', 'docker.socket'], check=True, stdout=-3, stderr=-3)
        mock_run.assert_any_call(['systemctl', '--user', 'stop', 'docker.service'], check=True, stdout=-3, stderr=-3)
        self.assertEqual(mock_run.call_count, 2)

    @patch('podman_docker_cli.disable_docker')
    @patch('podman_docker_cli.enable_podman')
    def test_action_podman_only(self, mock_enable_podman, mock_disable_docker):
        podman_docker_cli.action_podman_only()
        mock_enable_podman.assert_called_once()
        mock_disable_docker.assert_called_once()

    @patch('podman_docker_cli.disable_podman')
    @patch('podman_docker_cli.enable_docker')
    def test_action_docker_only(self, mock_enable_docker, mock_disable_podman):
        podman_docker_cli.action_docker_only()
        mock_enable_docker.assert_called_once()
        mock_disable_podman.assert_called_once()

    @patch('podman_docker_cli.enable_docker')
    @patch('podman_docker_cli.enable_podman')
    def test_action_both_enabled(self, mock_enable_podman, mock_enable_docker):
        podman_docker_cli.action_both_enabled()
        mock_enable_podman.assert_called_once()
        mock_enable_docker.assert_called_once()

    @patch('podman_docker_cli.disable_docker')
    @patch('podman_docker_cli.disable_podman')
    def test_action_both_disabled(self, mock_disable_podman, mock_disable_docker):
        podman_docker_cli.action_both_disabled()
        mock_disable_podman.assert_called_once()
        mock_disable_docker.assert_called_once()

if __name__ == '__main__':
    unittest.main()
