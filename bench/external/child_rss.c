#define _DEFAULT_SOURCE
#include <errno.h>
#include <signal.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>

static volatile sig_atomic_t child;

static void timeout_handler(int signal_number) {
    (void)signal_number;
    if (child > 0) {
        kill(-(pid_t)child, SIGKILL);
        kill((pid_t)child, SIGKILL);
    }
}

int main(int argc, char **argv) {
    if (argc < 3 || signal(SIGALRM, timeout_handler) == SIG_ERR) {
        return 125;
    }

    /* Fork only after exec has replaced the large Python address space. */
    pid_t pid = fork();
    if (pid == 0) {
        if (setpgid(0, 0) != 0) {
            _exit(125);
        }
        execvp(argv[2], argv + 2);
        _exit(127);
    }
    if (pid < 0) {
        return 125;
    }

    child = pid;
    alarm(180);
    int status;
    struct rusage usage;
    pid_t waited;
    do {
        waited = wait4(pid, &status, 0, &usage);
    } while (waited < 0 && errno == EINTR);
    alarm(0);
    child = 0;
    if (waited < 0) {
        return 125;
    }

    FILE *report = fopen(argv[1], "w");
    if (!report) {
        return 125;
    }
    int written = fprintf(report, "%ld\n", usage.ru_maxrss);
    if (fclose(report) != 0 || written < 0) {
        return 125;
    }
    return WIFEXITED(status) ? WEXITSTATUS(status) : 128 + WTERMSIG(status);
}
