#include <zephyr/kernel.h>
#include <zephyr/sys/printk.h>

static void shell_banner(void)
{
	printk("BalanceBot-X shell_app booted\n");
	printk("V0: debug shell placeholder active\n");
}

void main(void)
{
	shell_banner();

	while (1) {
		printk("shell_app heartbeat\n");
		k_sleep(K_SECONDS(2));
	}
}

