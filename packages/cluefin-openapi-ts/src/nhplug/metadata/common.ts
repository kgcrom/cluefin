import type { NhplugEndpointDefinition } from '../../core/types.js';

export const commonEndpoints: NhplugEndpointDefinition[] = [
  {
    methodName: 'getAccountList',
    path: '/n2/acctinfo',
    bodyMap: {},
    supportsCts: true,
    params: [
      {
        name: 'cts',
        required: false,
      },
    ],
  },
  {
    methodName: 'closeWebsocketSession',
    path: '/websocket/close/session',
    bodyMap: {},
    supportsCts: false,
    params: [],
  },
  {
    methodName: 'periodPnl',
    path: '/common/inquiry/v1/periodPnl',
    bodyMap: {
      act_no: 'actNo',
      iem_cd: 'iemCd',
      iqr_sta_dt: 'iqrStaDt',
      iqr_end_dt: 'iqrEndDt',
      bnc_tp_cd: 'bncTpCd',
      dmt_ose_dit_cd: 'dmtOseDitCd',
      iqr_dit: 'iqrDit',
      fc_sec_trd_nat_cd: 'fcSecTrdNatCd',
      cur_cd: 'curCd',
    },
    supportsCts: true,
    params: [
      {
        name: 'actNo',
        required: true,
      },
      {
        name: 'iqrStaDt',
        required: true,
      },
      {
        name: 'iqrEndDt',
        required: true,
      },
      {
        name: 'bncTpCd',
        required: true,
      },
      {
        name: 'dmtOseDitCd',
        required: true,
      },
      {
        name: 'iqrDit',
        required: true,
      },
      {
        name: 'fcSecTrdNatCd',
        required: true,
      },
      {
        name: 'iemCd',
        required: false,
      },
      {
        name: 'curCd',
        required: false,
      },
      {
        name: 'cts',
        required: false,
      },
    ],
  },
  {
    methodName: 'tradingPnl',
    path: '/common/inquiry/v1/tradingPnl',
    bodyMap: {
      act_no: 'actNo',
      iem_cd: 'iemCd',
      iqr_sta_dt: 'iqrStaDt',
      iqr_end_dt: 'iqrEndDt',
      bnc_tp_cd: 'bncTpCd',
      dmt_ose_dit_cd: 'dmtOseDitCd',
      iqr_dit: 'iqrDit',
      fc_sec_trd_nat_cd: 'fcSecTrdNatCd',
      cur_cd: 'curCd',
    },
    supportsCts: true,
    params: [
      {
        name: 'actNo',
        required: true,
      },
      {
        name: 'iqrStaDt',
        required: true,
      },
      {
        name: 'iqrEndDt',
        required: true,
      },
      {
        name: 'bncTpCd',
        required: true,
      },
      {
        name: 'dmtOseDitCd',
        required: true,
      },
      {
        name: 'iqrDit',
        required: true,
      },
      {
        name: 'fcSecTrdNatCd',
        required: true,
      },
      {
        name: 'iemCd',
        required: false,
      },
      {
        name: 'curCd',
        required: false,
      },
      {
        name: 'cts',
        required: false,
      },
    ],
  },
  {
    methodName: 'periodPnlDetail',
    path: '/common/inquiry/v1/periodPnlDetail',
    bodyMap: {
      act_no: 'actNo',
      bnc_tp_cd: 'bncTpCd',
      iqr_dit: 'iqrDit',
      orr_dt: 'orrDt',
      fc_sec_trd_nat_cd: 'fcSecTrdNatCd',
      cur_cd: 'curCd',
    },
    supportsCts: true,
    params: [
      {
        name: 'actNo',
        required: true,
      },
      {
        name: 'bncTpCd',
        required: true,
      },
      {
        name: 'iqrDit',
        required: true,
      },
      {
        name: 'orrDt',
        required: true,
      },
      {
        name: 'fcSecTrdNatCd',
        required: true,
      },
      {
        name: 'curCd',
        required: true,
      },
      {
        name: 'cts',
        required: false,
      },
    ],
  },
];

export type CommonMethodName =
  | 'getAccountList'
  | 'closeWebsocketSession'
  | 'periodPnl'
  | 'tradingPnl'
  | 'periodPnlDetail';
