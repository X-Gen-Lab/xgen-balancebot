#include <zephyr/kernel.h>
#include <zephyr/sys/printk.h>

static void factory_banner(void)
{
	printk("BalanceBot-X factory_test_app booted\n");
	printk("V0: production-test placeholder active\n");
}

void main(void)
{
	factory_banner();

	while (1) {
		printk("factory_test_app heartbeat\n");
		k_sleep(K_SECONDS(3));
	}
}

