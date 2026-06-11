#include <zephyr/kernel.h>
#include <zephyr/sys/printk.h>

static void balance_banner(void)
{
	printk("BalanceBot-X balance_app booted\n");
	printk("V0: control-loop placeholder active\n");
}

void main(void)
{
	balance_banner();

	while (1) {
		printk("balance_app heartbeat\n");
		k_sleep(K_SECONDS(1));
	}
}

