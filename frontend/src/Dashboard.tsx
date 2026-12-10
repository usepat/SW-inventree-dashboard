// Import for type checking
import {
  checkPluginVersion,
  type InvenTreePluginContext,
  InvenTreeTable,
  type TableColumn,
  useTable
} from '@inventreedb/ui';
import { Alert, Stack, Title } from '@mantine/core';
import { type JSX, useMemo } from 'react';

interface DeviceRecord {
  device_snr: string;
  stock_item_id: string | null;
  customer_ref: string | null;
  customer_id: string | null;
  sales_order_ref: string | null;
  sales_order_id: string | null;
  firmware_boot: string | null;
  firmware_app: string | null;
  config: string | null;
}

/**
 * Render a custom dashboard item with the provided context
 * Refer to the InvenTree documentation for the context interface
 * https://docs.inventree.org/en/stable/extend/plugins/ui/#plugin-context
 */
function PluginDeviceTableDashboardItem({
  context
}: {
  context: InvenTreePluginContext;
}) {
  const supportsTables = useMemo(() => !!context.tables, [context.tables]);

  // State management for the API driven table
  const tableState = useTable('plugin-device-table');

  const columns: TableColumn<DeviceRecord>[] = [
    {
      title: 'Serial Number',
      accessor: 'device_snr'
    },
    {
      title: 'Sales Order',
      accessor: 'sales_order_ref'
    },
    {
      title: 'Customer',
      accessor: 'customer_ref'
    },
    {
      title: 'FW Bootloader',
      accessor: 'firmware_boot'
    },
    {
      title: 'FW Application',
      accessor: 'firmware_app'
    },
    {
      title: 'Config',
      accessor: 'config'
    }
  ];

  const tableProps = {
    enableSelection: false,
    enablePagination: true,
    enableRefresh: true,
    enableSearch: true,
    onCellClick: ({
      event,
      record,
      column
    }: {
      event: any;
      record: any;
      column: any;
    }) => {
      event.preventDefault();
      if (column.accessor === 'device_snr' && record.stock_item_id) {
        context.navigate(`/stock/item/${record.stock_item_id}/`);
      } else if (
        column.accessor === 'sales_order_ref' &&
        record.sales_order_id
      ) {
        context.navigate(`/sales/sales-order/${record.sales_order_id}/`);
      } else if (column.accessor === 'customer_ref' && record.customer_id) {
        context.navigate(`/company/${record.customer_id}/`);
      }
    }
  };

  let element: JSX.Element;
  if (supportsTables) {
    element = (
      <InvenTreeTable
        url={'/plugin/plugin-device-table/devices/'}
        tableState={tableState}
        context={context}
        props={tableProps}
        columns={columns}
      />
    );
  } else {
    element = (
      <Alert title='Table Not Supported' color='red'>
        {'This version of InvenTree does not support tables within plugins.'}
        <br />
        {
          'Please upgrade to a more recent version of InvenTree to use this feature.'
        }
      </Alert>
    );
  }

  // Render a simple grid of data
  return (
    <Stack gap='sm'>
      <Title order={4}>PluginDeviceTable</Title>

      {element}
    </Stack>
  );
}

// This is the function which is called by InvenTree to render the actual dashboard
//  component
export function RenderPluginDeviceTableDashboardItem(
  context: InvenTreePluginContext
) {
  checkPluginVersion(context);
  return <PluginDeviceTableDashboardItem context={context} />;
}
